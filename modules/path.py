import os.path
import re

try:
    from nt import _getfinalpathname
    from sys import getwindowsversion
    assert getwindowsversion().major >= 6

    def realpath(path):
        """Resolve symlinks and return real path to file.

        Note:
            This is a fix for the issue of `os.path.realpath()` not to resolve
            symlinks on Windows as it is an alias to `os.path.abspath()` only.
            see: http://bugs.python.org/issue9949

            This fix applies to local paths only as symlinks are not resolved
            by _getfinalpathname on network drives anyway.

            Also note that _getfinalpathname in Python 3.3 throws
            `NotImplementedError` on Windows versions prior to Windows Vista,
            hence we fallback to `os.path.abspath()` on these platforms.

        Arguments:
            path (string): The path to resolve.

        Returns:
            string: The resolved absolute path if exists or path as provided
                otherwise.
        """
        pass

except (AttributeError, ImportError, AssertionError):
    def realpath(path):
        """Resolve symlinks and return real path to file.

        Arguments:
            path (string): The path to resolve.

        Returns:
            string: The resolved absolute path.
        """
        pass


def is_work_tree(path):
    """Check if 'path' is a valid git working tree.

    A working tree contains a `.git` directory or file.

    Arguments:
        path (string): The path to check.

    Returns:
        bool: True if path contains a '.git'
    """
    pass


def split_work_tree(file_path):
    """Split the 'file_path' into working tree and relative path.

    The file_path is converted to a absolute real path and split into
    the working tree part and relative path part.

    Note:
        This is a local alternative to calling the git command:

            git rev-parse --show-toplevel

    Arguments:
        file_path (string): Absolute path to a file.

    Returns:
        A tuple of two the elements (working tree, file path).
    """
    pass




def translate_to_wsl(path):
    """Translate a windows path to unix path for WSL.

    WSL stands for Windows Subsystem for Linux and allows to run native linux
    programs on Windows. In order to access Windows' filesystem the local
    drives are mounted to /mnt/<Drive> within the WSL shell. This little helper
    function translates a windows path to such a WSL compatible path.

    Note:
        This function works for local files only at the moment.

    Arguments:
        path (string): the windows path to translate to unix path

    Returns:
        string: the unix path to be used by calls to programs running on WSL

    Raises:
        FileNotFoundError: if path is an UNC path.
    """
    pass
