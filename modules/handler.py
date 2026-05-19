import codecs
import functools
import os
import re
import subprocess

import sublime

try:
    from charset_normalizer import from_bytes as charset_from_bytes
except ImportError:
    charset_from_bytes = None

from . import path
from . import utils
from .promise import Promise
from .promise import PromiseError
from .tasks import execute_async
from .temp import TempFile
from .utils import WIN32
from .view import GitGutterViewCache

_HAVE_MINI_DIFF = hasattr(sublime.View, "set_reference_document")

# Compiled regex pattern to parse first `git status -s -b` line.
#
#     (\S+(?=\.{3})|\S+(?!\.{3}$))
#         The local branch consists of any none whitespace character followed
#         by three dots or located at the end of string without containing them.
#
#     \.{3}(\S+)
#         If three dots are found, the tracked remote follows them.
#
#     \[(?:ahead (\d+))?(?:, )?(?:behind (\d+))?\]
#         If a tracked remote exists, the number of commits the local branch is
#         ahead and behind the remote is optionally available, too.
_STATUS_RE = re.compile(
    r'## (\S+(?=\.{3})|\S+(?!\.{3}$))(?:\.{3}(\S+)(?: \[(?:ahead (\d+))?(?:, )?(?:behind (\d+))?\])?)?')

_BUFSIZE = 2**15


class GitGutterHandler(object):

    # The list of all instances' binaries which don't work properly.
    # For each view/project a unique "git_binary" setting can be applied.
    # To display error messages only once per binary, none working binaries
    # need to be tracked here.
    _missing_binaries = set()

    # The working tree / compare target map as class wide attribute.
    # It is initialized once and keeps the values of all object instantces.
    _compare_against_mapping = {}

    def __init__(self, view, settings):
        """Initialize GitGutterHandler object."""
        self.settings = settings
        # attached view being tracked
        self.view = view
        # the view content being mirrored to disk
        self.view_cache = GitGutterViewCache(view)
        # cached view file name to detect renames
        self._view_file_name = None
        # path to temporary file with git index content
        self._git_temp_file = None
        # temporary file contains up to date information
        self._git_temp_file_valid = False
        # real path to current work tree
        self._git_tree = None
        # relative file path in work tree
        self._git_path = None
        # file is part of the git repository
        self.git_tracked = False
        # compare target commit hash
        self._git_compared_commit = None
        # cached git diff result for diff popup
        self._git_diff_cache = ''
        # cached git binary checked for version
        self._git_binary = None
        # PEP-440 conform git version (major, minor, patch)
        self._git_version = None
        # local dictionary of environment variables
        self._git_env = None
        # git is accessed via WSL on Windows 10
        self._git_wsl = False

    def version(self, validate):
        """Return git executable version.

        The version string is used to check, whether git executable exists and
        works properly. It may also be used to enable functions with newer git
        versions.

        As the "git_binary" setting may be view/project specific and may change
        at each time it needs to be checked in proper situations to validate
        whether git still works properly.

        Arguments:
            validate (bool): If True force updating version string. Use cached
                value otherwise.
        Returns:
            tuple: PEP-440 conform git version (major, minor, patch)
        """
        if not validate:
            return self._git_version

        # check if the git binary setting has changed
        git_binary = self.settings.git_binary
        if self._git_binary != git_binary:
            self._git_binary = git_binary
            self._git_version = None
            # a unix like path on windows means running git via WSL
            self._git_wsl = WIN32 and self._git_binary.startswith('/')

        if self._git_version is None:
            is_missing = self._git_binary in self._missing_binaries
            git_version = ''

            # Query git version synchronously
            try:
                proc = self.popen([self._git_binary, '--version'])
                proc.wait(1.0)
                git_version = proc.stdout.read().decode('utf-8')

            except subprocess.TimeoutExpired as error:
                proc.kill()
                git_version = proc.stdout.read().decode('utf-8')
                if not is_missing and self.settings.get('debug'):
                    utils.log_message(str(error))

            except Exception as error:
                if not is_missing and self.settings.get('debug'):
                    utils.log_message(str(error))

            # Parse version string like (git version 2.12.2.windows.1)
            match = re.match(r'git version (\d+)\.(\d+)\.(\d+)', git_version)
            if match:
                # PEP-440 conform git version (major, minor, patch)
                self._git_version = tuple(int(g) for g in match.groups())
                if is_missing:
                    utils.log_message(self._git_binary + ' is back on duty!')
                    self._missing_binaries.discard(self._git_binary)

            elif not is_missing:
                utils.log_message(self._git_binary + ' not found or working!')
                if self.settings.get('debug'):
                    utils.log_message(
                        '"git --version" returned "{}"'.format(git_version))
                self._missing_binaries.add(self._git_binary)

        return self._git_version

    @property
    def repository_name(self):
        """Return the folder name of the working tree as repository name."""
        pass

    def work_tree(self, validate=False):
        """Return the real path of a valid work-tree or None.

        Arguments:
            validate (bool): If True check whether the file is part of a valid
                             git repository or return the cached working tree
                             path only on False.
        """
        pass

    def work_tree_supported(self):
        """The path of the working directory is accessible by git.

        Windows Subsystem for Linux automatically maps local drive letters to
        /mnt only. UNC paths would need to be mounted manually, which is not
        supported by GitGutter at the moment.

        Returns:
            bool:
                True if not running in WSL mode or path is a local drive
                False if the working tree is no local drive in WSL mode.
        """
        pass

    def translate_path_to_wsl(self, filename):
        """Translate filename to a WSL compatible unix path on demand.

        Arguments:
            filename (string):
                The path string to optionally translate to unix style.

        Returns:
            string:
                A unix like path if git is executed via Windows Subsystem for
                Linux (WSL) on a Windows 10 machine or `filename` otherwise.
        """
        pass

    def is_rebase_active(self):
        """Returns True if a rebase is active in the repository."""
        pass

    def get_compare_against(self):
        """Return the compare target for a view.

        If interactivly specified a compare target for the view's repository,
        use it first, then try view's settings, which includes project
        settings and preferences. Finally try GitGutter.sublime-settings or
        fall back to HEAD if everything goes wrong to avoid exceptions.

        Returns:
            string: HEAD/branch/tag/remote/commit
                The reference to compare the view against.
        """
        pass

    def set_compare_against(self, compare_against, refresh=False):
        """Apply a new branch/commit/tag string the view is compared to.

        If one of the settings 'focus_change_mode' or 'live_mode' is true,
        the view, is automatically compared by 'on_activate' event when
        returning from a quick panel and therefore the command 'git_gutter'
        can be omitted. This assumption can be overridden by 'refresh' for
        commands that do not show a quick panel.

        Arguments:
            compare_against (string): The branch, commit or tag as returned
                from 'git show-ref' to compare the view against
            refresh (bool): True to force git diff and update GUI
        """
        pass

    def format_compare_against(self):
        """Format the compare against setting to use for display."""
        pass

    def in_repo(self):
        """Return true, if the most recent `git show` returned any content.

        If `git show` returns empty content, any diff will result in
        all lines added state and the view's file is most commonly untracked.
        """
        pass

    def is_git_file_valid(self):
        """Return True if temporary file is marked up to date."""
        pass

    def invalidate_git_file(self):
        """Invalidate all cached results of recent git commands."""
        pass

    def reset_git_file(self):
        """Reset cached information of the commited file."""
        pass

    def update_git_file(self):
        """Update file from git index and write it to a temporary file.

        Query the compare target's object id from git, if the compare target
        is not a specific hash already. Then read the file from git index only,
        if the commit has changed since last call. If the commit is still the
        same the file did not change, too and reading it would waste resources.

        Returns:
            Promise resolved with True if the temporary file was updated.
        """
        pass

    def _update_from_commit(self, compared_id):
        """Update git file from commit, if the commit id changed.

        The compared_id is compared to the last compare target. If it changed,
        the temporary git file is updated from the provided commit.

        Arguments:
            compared_id (string): Full hash of the commit the view is currently
                compared against.

        Returns:
            bool: True if temporary file was updated, False otherwise.
        """
        pass

    def _check_git_file(self, compared_id, output):
        """Check the result of the git cat-file command.

        The function resolves the promise with True to indicate the
        updated git file.

        Arguments:
            compared_id (string): The new compare target's object id to store.
            output (integer): The size of the file.
                   (PromiseError): An error object indicating failure.

        Returns:
            bool: True if file was written to disc successfully.
        """
        pass

    def diff(self):
        """Run git diff to check for inserted, modified and deleted lines.

        Returns:
            Promise: The Promise object containing the processed git diff.
        """
        pass

    def _run_diff(self, updated_git_file):
        """Call git diff and return the decoded unified diff string.

        Arguments:
            updated_git_file (bool): Is True if the file was updated
                from git database since last call.
        Returns:
            tuple: (first_line, last_line, [inserted], [modified], [deleted])
                The processed result of git diff with the information about
                the modifications of the file.
            None: Returns None if nothing has changed since last call.
        """
        pass


    def _decode_content(self, content):
        if content is not None:
            encoding = self.view_cache.python_friendly_encoding()
            try:
                return content.decode(encoding)
            except Exception:
                detected_encoding = 'utf-8'
                if charset_from_bytes is not None:
                    charset_match = charset_from_bytes(content).best()
                    if charset_match:
                        detected_encoding = charset_match.encoding
                        if charset_match.bom and detected_encoding == "utf_8":
                            detected_encoding += "_sig"

                if encoding != detected_encoding:
                    return content.decode(detected_encoding, 'ignore')

                raise

        return None

    @staticmethod
    def process_diff(diff_str):
        r"""Parse unified diff with 0 lines of context.

        Hunk range info format:
          @@ -3,2 +4,0 @@
            Hunk originally starting at line 3, and occupying 2 lines, now
            starts at line 4, and occupies 0 lines, i.e. it was deleted.
          @@ -9 +10,2 @@
            Hunk size can be omitted, and defaults to one line.

        Dealing with ambiguous hunks:
          "A\nB\n" -> "C\n"
          Was 'A' modified, and 'B' deleted? Or 'B' modified, 'A' deleted?
          Or both deleted? To minimize confusion, let's simply mark the
          hunk as modified.

        Arguments:
            diff_str (string): The unified diff string to parse.

        Returns:
            tuple: (first, last, [inserted], [modified], [deleted])
                A tuple with meta information of the diff result.
        """
        pass

    def diff_changed_blocks(self):
        """Create a list of all changed code blocks from cached diff result.

        Returns:
            list: A list with the row numbers of all changed code blocks.
        """
        pass

    def diff_line_change(self, row):
        """Use cached diff result to extract the changes of a certain line.

        Arguments:
            row (int): The row to find the changes for

        Returns:
            tuple: The tuple contains 4 items of information about changes
                around the row with (deleted_lines, start, size, meta).
        """
        pass

    def untracked(self):
        """Determine whether the view shows an untracked file."""
        pass

    def ignored(self):
        """Determine whether the view shows an ignored file."""
        pass

    def git_commits(self):
        r"""Query all commits.

        The git output will have following format splitted by \a:
            <hash> <title>
            <name> <email>
            <date> (<time> ago)
        """
        pass

    def git_file_commits(self):
        r"""Query all commits with changes to the attached file.

        The git output will have following format splitted by \a:
            <timestamp>
            <hash> <title>
            <name> <email>
            <date> (<time> ago)
        """
        pass

    def git_branches(self):
        """Query all branches of the file's repository."""
        pass

    def git_tags(self):
        """Query all tags of the file's repository.

        Use the plumping for-each-ref to read the tag information.
        Both tagger- and committer- name/date are read because the first one
        is valid for annoted and later for simple tags.
        """
        pass


    def git_branch_status(self):
        """Query the current status of the file's repository."""
        pass

    def git_compare_commit(self, compare_against):
        """Query the commit hash of the compare target.

        Arguments:
            compare_against  - The reference to compare against if not a hash.
        """
        pass

    def git_blame(self, row):
        """Call git blame to find out who changed a specific line of code"""
        pass

    def git_read_file(self, commit):
        """Read the content of the file from specific commit.

        This method uses `git cat-files` to read the file content from git
        index to enable support of smudge filters (fixes Issue #74). Git
        applies smudge filters to some commands like `archive`, `diff`,
        `checkout` and `cat-file` only, but not to commands like `show`.

        Arguments:
            commit (string): The identifier of the commit to read file from.

        Returns:
            Promise: A promise to read the content of a file from git index.

            The Promise resolves with the number of bytes written to the cache
            in case of success.

            The Promise resolves with PromiseError if the cache file could not
            be created, opened or written data to, if git failed to run or
            returned a none-zero exit code other than 128 (file not found).
        """
        pass

    def execute_async(self, args, decode=True):
        """Execute a git command asynchronously and return a Promise.

        Arguments:
            args (list): The command line arguments used to run git.
            decode (bool): If True the git's output is decoded assuming utf-8
                      which is the default output encoding of git.

        Returns:
            Promise: A promise to return the git output in the future.
        """
        def task_fn(resolve, decode, args):
            """The task to run asynchronously which resolves the Promise.

            Arguments:
                resolve (callable):
                    The function to be called to resolve the Promise.
                decode (bool):
                    True to decode the binary output to text.
                args (list):
                    A list of arguments to pass to `subprocess.Popen`.
            """
            pass

        return execute_async(task_fn, decode, args)

    def popen(self, args, stdout=subprocess.PIPE):
        """Prepare the environment and spawn the subprocess.

        Arguments:
            args (list):
                A list of arguments to pass to `subprocess.Popen`.
            stdout (int or stream):
                The target of the output of the spawned subprocess.
                It defaults to `subprocess.PIPE` to retrieve output via stdout,
                but can also be a filestream to directly write the content to
                a file on disk.
        Returns:
            subprocess.Popen: The object of the spawned subprocess.
        """
        startupinfo = None
        if WIN32:
            startupinfo = subprocess.STARTUPINFO()
            startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW

        # run git through wsl.exe
        if self._git_wsl:
            args.insert(0, "wsl")

        # update private environment
        if self._git_env is None:
            self._git_env = os.environ.copy()
            for key, value in self.settings.get('env', {}).items():
                if value is None:
                    del self._git_env[key]
                else:
                    self._git_env[key] = str(value)

        return subprocess.Popen(
            args=args,
            cwd=self._git_tree,
            env=self._git_env,
            bufsize=_BUFSIZE,
            startupinfo=startupinfo,
            stdin=subprocess.PIPE,   # python 3.3 bug on Win7
            stderr=subprocess.PIPE,
            stdout=stdout
        )
