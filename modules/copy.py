import sublime

from .utils import line_from_kwargs


def copy_from_commit(git_gutter, **kwargs):
    """Copy the content from commit.

    Arguments:
        git_gutter (GitGutterCommand):
            The main command object, which represents GitGutter
            and called this functiond.
        kwargs (dict):
            The arguments passed from GitGutterRevertChangesCommand
            to GitGutterCommand.

            valid kwargs are:
                line (int): zero-based line number within the hunk to copy
                point (int): zero based text position within the hunk to copy
    """
    pass
