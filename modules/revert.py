from .utils import line_from_kwargs


def revert_change(git_gutter, **kwargs):
    """Revert changed hunk under the cursor.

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


def revert_change_impl(view, diff_info):
    """Revert changes defined by diff_info.

    Arguments:
        view (sublime.View):
            The view in which the changes are to revert.
        diff_info (tuple):
            All the information required to revert the changes.
    """
    pass
