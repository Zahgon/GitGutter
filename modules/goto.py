

def next_change(git_gutter, **kwargs):
    """Move cursor to the beginning of the next changed hunk.

    Arguments:
        git_gutter (GitGutterCommand):
            The main command object, which represents GitGutter.
        kwargs (dict):
            The arguments received from the `run_command`.
            This argument is declared to create a common interface being used
            by the GitGutterCommand object.

    Valid kwargs are:
        count (int):
            The number of calls to jump_func to determine the destination.
            Defaults to 1 if the argument is missing or invalid.
        wrap (bool):
            If False, stop searching for the next hunk at document boundaries,
            continue otherwise. If wrap is None, the 'next_prev_change_wrap'
            setting is used.
    """
    pass


def prev_change(git_gutter, **kwargs):
    """Move cursor to the beginning of the previous changed hunk.

    Arguments:
        git_gutter (GitGutterCommand):
            The main command object, which represents GitGutter.
        kwargs (dict):
            The arguments received from the `run_command`.
            This argument is declared to create a common interface being used
            by the GitGutterCommand object.

    Valid kwargs are:
        count (int):
            The number of calls to jump_func to determine the destination.
            Defaults to 1 if the argument is missing or invalid.
        wrap (bool):
            If False, stop searching for the next hunk at document boundaries,
            continue otherwise. If wrap is None, the `next_prev_change_wrap`
            setting is used.
    """
    pass


def _goto_change(git_gutter, jump_func, count, wrap):
    """Get a tuple of changes and goto the next one found by jump_func.

    Arguments:
        git_gutter (GitGutterCommand):
            The main command object, which represents GitGutter.
        jump_func (function):
            The function to use to select the next hunk from the list of changes.
        count (int):
            The number of calls to jump_func to determine the destination.
            Defaults to 1 if the argument is missing or invalid.
        wrap (bool):
            If False, stop searching for the next hunk at document boundaries,
            continue otherwise. If wrap is None, the `next_prev_change_wrap`
            setting is used.
    """
    pass


def _find_next_change(changes, current_row, wrap):
    """Find the next line after current row in changes.

    Arguments:
        changes (list):
            The list of first lines of changed hunks.
        current_row (int):
            The row to start searching from.
        wrap (bool):
            If True continue with first change after end of file.

    Returns:
        int: The next line in changes.
    """
    pass


def _find_prev_change(changes, current_row, wrap):
    """Find the previous line before current row in changes.

    Arguments:
        changes (list):
            The list of first lines of changed hunks.
        current_row (int):
            The row to start searching from.
        wrap (bool):
            If True continue with first change after end of file.

    Returns:
        int: The previous line in changes.
    """
    pass
