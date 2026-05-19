import time
from functools import partial

from .utils import line_from_kwargs

# A set of all supported variables
BLAME_VARIABLES = frozenset([
    'line_commit',
    'line_previous',
    'line_summary',
    'line_author',
    'line_author_mail',
    'line_author_age',
    'line_author_time',
    'line_author_tz',
    'line_committer',
    'line_committer_mail',
    'line_committer_age',
    'line_committer_time',
    'line_committer_tz'
])


def run_blame(git_gutter, **kwargs):
    """Call git blame for the requested or active row and add phantom.

    Arguments:
        git_gutter (GitGutterCommand):
            The main command object, which represents GitGutter.
        kwargs (dict):
            The arguments received from the `run_command`.
            This argument is declared to create a common interface being used
            by the GitGutterCommand object.

    Valid kwargs are:
        line (int):
            The zero based line number to run the git blame command for.
        point (int):
            The text point to use in order to calculate the line to run the
            git blame command for.
    """
    pass


def _render_blame(git_gutter, show_inline, show_status, contents):
    """Decode the git blame output and update status bar and phantoms."""
    pass


def format_ago(timestamp):
    """Return the human readable time elapsed since `timestamp`."""
    pass


def format_time(timestamp):
    """Return the human readable time of `timestamp`."""
    pass
