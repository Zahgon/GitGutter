import sublime


def set_against_commit(git_gutter, **kwargs):
    """Show a quick panel with commits to be chosen from as compare against.

    Arguments:
        git_gutter (GitGutterCommand): The main command object, which
            represents GitGutter.
        kwargs (dict): The arguments received from the `run_command`.
            This argument is declared to create a common interface being used
            by the GitGutterCommand object.
    """
    pass


def set_against_file_commit(git_gutter, **kwargs):
    """Show a quick panel with commits to be chosen from as compare against.

    Arguments:
        git_gutter (GitGutterCommand): The main command object, which
            represents GitGutter.
        kwargs (dict): The arguments received from the `run_command`.
            This argument is declared to create a common interface being used
            by the GitGutterCommand object.
    """
    pass


def set_against_branch(git_gutter, **kwargs):
    """Show a quick panel with branches to be chosen from as compare against.

    Arguments:
        git_gutter (GitGutterCommand): The main command object, which
            represents GitGutter.
        kwargs (dict): The arguments received from the `run_command`.
            This argument is declared to create a common interface being used
            by the GitGutterCommand object.
    """
    pass


def set_against_tag(git_gutter, **kwargs):
    """Show a quick panel with tags to be chosen from as compare against.

    Arguments:
        git_gutter (GitGutterCommand): The main command object, which
            represents GitGutter.
        kwargs (dict): The arguments received from the `run_command`.
            This argument is declared to create a common interface being used
            by the GitGutterCommand object.
    """
    pass


def set_against_head(git_gutter, **kwargs):
    """Set HEAD as compare target.

    Arguments:
        git_gutter (GitGutterCommand): The main command object, which
            represents GitGutter.
        kwargs (dict): The arguments received from the `run_command`.
            This argument is declared to create a common interface being used
            by the GitGutterCommand object.
    """
    pass


def set_against_origin(git_gutter, **kwargs):
    """Set origin as compare target.

    Arguments:
        git_gutter (GitGutterCommand): The main command object, which
            represents GitGutter.
        kwargs (dict): The arguments received from the `run_command`.
            This argument is declared to create a common interface being used
            by the GitGutterCommand object.
    """
    pass


def show_compare(git_gutter, **kwargs):
    """Show a dialog to display current compare target.

    Arguments:
        git_gutter (GitGutterCommand): The main command object, which
            represents GitGutter.
        kwargs (dict): The arguments received from the `run_command`.
            This argument is declared to create a common interface being used
            by the GitGutterCommand object.
    """
    pass
