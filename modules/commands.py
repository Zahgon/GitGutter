import os

import sublime
import sublime_plugin

from . import blame
from . import compare
from . import copy
from . import events
from . import goto
from . import handler
from . import popup
from . import revert
from . import settings
from . import show_diff
from . import utils

from .annotation import GitGutterLineAnnotation
from .statusbar import GitGutterStatusBar

# the reason why evaluation is skipped, which is printed to console
# if debug is set true and evaluation.
DISABLED_REASON = {
    1: 'disabled in settings',
    2: 'view is transient',
    3: 'view is scratch',
    4: 'view is readonly',
    5: 'view is a widget',
    6: 'view is a REPL',
    7: 'view encoding is Hexadecimal',
    8: 'file not in a working tree',
    9: 'git is not working',
    10: 'UNC paths not supported by WSL',
    11: 'git rebase is active'
}


class GitGutterCommand(sublime_plugin.TextCommand):

    # The map of sub commands and their implementation
    commands = {
        'blame': blame.run_blame,
        'jump_to_next_change': goto.next_change,
        'jump_to_prev_change': goto.prev_change,
        'compare_against_commit': compare.set_against_commit,
        'compare_against_file_commit': compare.set_against_file_commit,
        'compare_against_branch': compare.set_against_branch,
        'compare_against_tag': compare.set_against_tag,
        'compare_against_head': compare.set_against_head,
        'compare_against_origin': compare.set_against_origin,
        'show_compare': compare.show_compare,
        'show_diff_popup': popup.show_diff_popup,
        'copy_from_commit': copy.copy_from_commit,
        'revert_change': revert.revert_change
    }

    def __init__(self, *args, **kwargs):
        """Initialize GitGutterCommand object."""
        sublime_plugin.TextCommand.__init__(self, *args, **kwargs)
        self.settings = settings.ViewSettings(self.view)
        self.git_handler = handler.GitGutterHandler(self.view, self.settings)
        self.line_annotation = GitGutterLineAnnotation(self.view, self.settings)
        self.status_bar = GitGutterStatusBar(self.view, self.settings)
        self.show_diff_handler = show_diff.GitGutterShowDiff(self.git_handler, self.status_bar)

        # Last enabled state for change detection
        self._state = -1

    def is_enabled(self, **kwargs):
        """Determine if `git_gutter` command is _enabled to execute."""
        pass

    def run(self, edit, **kwargs):
        """API entry point to run the `git_gutter` command."""
        pass

    def update_git_status(self):
        """Update git repository status.

        Try to reduce the amount of information to retrieve via git by
        analysizng the variables defined in the template. Don't waste CPU time
        if the template is quite simple.
        """
        pass


class GitGutterBaseCommand(sublime_plugin.TextCommand):
    """The base command proxies all commands to the git_gutter command."""

    # The action to proxy to git_gutter command.
    ACTION = ''




class GitGutterBlameCommand(GitGutterBaseCommand):
    ACTION = 'blame'


class GitGutterShowCompareCommand(GitGutterBaseCommand):
    ACTION = 'show_compare'


class GitGutterCompareHeadCommand(GitGutterBaseCommand):
    ACTION = 'compare_against_head'


class GitGutterCompareOriginCommand(GitGutterBaseCommand):
    ACTION = 'compare_against_origin'


class GitGutterCompareCommitCommand(GitGutterBaseCommand):
    ACTION = 'compare_against_commit'


class GitGutterCompareFileCommitCommand(GitGutterBaseCommand):
    ACTION = 'compare_against_file_commit'


class GitGutterCompareBranchCommand(GitGutterBaseCommand):
    ACTION = 'compare_against_branch'


class GitGutterCompareTagCommand(GitGutterBaseCommand):
    ACTION = 'compare_against_tag'


class GitGutterNextChangeCommand(GitGutterBaseCommand):
    ACTION = 'jump_to_next_change'


class GitGutterPrevChangeCommand(GitGutterBaseCommand):
    ACTION = 'jump_to_prev_change'


class GitGutterCopyFromCommitCommand(GitGutterBaseCommand):
    ACTION = 'copy_from_commit'


class GitGutterRevertChangeCommand(GitGutterBaseCommand):
    ACTION = 'revert_change'


class GitGutterDiffPopupCommand(GitGutterBaseCommand):
    """The git_gutter_diff_popup command implemention."""
    ACTION = 'show_diff_popup'

    def is_enabled(self):
        """Enable command if mdpopups is available."""
        pass

    def is_visible(self):
        """Show command in main menu only if mdpopups is available."""
        pass

    def run(self, edit, point=None, highlight_diff=None, flags=0):
        """Run git_gutter(show_diff_popup, ...) command.

        Note:
            Don't use run() of the base class to explicitly pusblish
            the command parameters.

        Arguments:
            edit (Edit):
                The edit object to identify this operation (unused).
            point (int):
                The text position to show the diff popup for.
            highlight_diff (string or bool):
                The desired initial state of dispayed popup content.
                "default": show old state of the selected hunk
                "diff": show diff between current and old state
            flags (int):
                One of Sublime Text's popup flags.
        """
        pass


class GitGutterReplaceTextCommand(sublime_plugin.TextCommand):
    """The git_gutter_replace_text command implementation."""

    def run(self, edit, start, end, text):
        """Replace the content of a region with new text.

        Arguments:
            edit (Edit):
                The edit object to identify this operation.
            start (int):
                The beginning of the Region to replace.
            end (int):
                The end of the Region to replace.
            text (string):
                The new text to replace the content of the Region with.
        """
        pass


class GitGutterEnableViewCommand(sublime_plugin.TextCommand):

    def is_checked(self):
        """Return check mark state for menu items."""
        pass

    def is_visible(self, enabled=None):
        """The command is visible if it would change the setting.

        Arguments:
            enabled (bool):
                The desired state of GitGutter if True or False.
                If none the current state is toggled.
        """
        pass

    def run(self, edit, enabled=None):
        """Enable or disable GitGutter.

        Arguments:
            edit (sublime.Edit):
                not used.
            enabled (bool):
                The desired state of GitGutter if True or False.
                If none the current state is toggled.
        """
        pass
