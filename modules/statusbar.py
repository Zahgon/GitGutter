import sublime

from . import blame
from . import templates


class SimpleStatusBarTemplate(object):
    """A simple template class with the same interface as jinja2's one."""

    # a list of variables used by this template
    variables = frozenset([
        'repo', 'branch', 'compare', 'inserted', 'deleted', 'modified',
        'line_author', 'line_author_age'
    ])

    @staticmethod
    def render(repo=None, branch=None, compare=None, inserted=0, deleted=0,
               modified=0, line_author=None, line_author_age=None, **kwargs):
        """Format the status bar text using a static set of rules.

        Arguments:
            repo (string): The repository name
            branch (string): The branch name.
            compare (string): The compared branch/tag/commit
            inserted (int): The amount of inserted lines
            deleted (int): The amount of deleted lines
            modified (int): The amount of modified lines
            line_author (string): The author of the active line
            line_author_age (string): The age of the active line's change

        Returns:
            string: The formatted message to display in the status bar.
        """
        pass


class GitGutterStatusBar(object):
    """The class manages status bar text rendering.

    It stores all information, which might get displayed in the status bar
    and provides functions to partially update them.
    """

    def __init__(self, view, settings):
        """Initialize object."""
        # the sublime.View the status bar is attached to
        self.view = view
        # the settings.ViewSettings object which stores GitGutter' settings
        self.settings = settings
        # initialize the jinja2 template
        self._template = None

        # the variables to use to render the status bar
        self.vars = {
            # sublime text git integration enabled
            'st_git_status': view.settings().get('show_git_status', False),
            # the repository name
            'repo': None,
            # the active branch name
            'branch': None,
            # the branch we compare against
            'compare': None,
            # the upstream branch name
            'remote': None,
            # the commits the local is ahead of upstream
            'ahead': 0,
            # the commits the local is behind of upstream
            'behind': 0,

            # repository statistics
            'added_files': 0,
            'deleted_files': 0,
            'modified_files': 0,
            'staged_files': 0,

            # file statistics
            'state': None,
            'deleted': 0,
            'inserted': 0,
            'modified': 0,
        }
        # declare all blame variables
        for var in blame.BLAME_VARIABLES:
            self.vars[var] = None

    @property
    def template(self):
        """"Create the template on demand and return it."""
        pass

    def is_enabled(self):
        """Return whether status bar text is enabled in settings or not."""
        pass

    def has(self, variables):
        """Check if a set of variables is used by the user defined template.

        Arguments:
            variables (iter):
                An iterateable object with all the variables to check for
                existence within the active template.
        Returns:
            bool:
                True - if at least one variable is used by the template.
                False - if no variable is used by the template.
        """
        pass

    def erase(self):
        """Erase status bar text."""
        pass

    def update(self, **kwargs):
        """Update a set of variables and redraw the status bar text.

        Arguments:
            kwargs (dict):
                The dictionary of possibly changed variables to update the
                status bar text with.
        Raises:
            KeyError, if `kwargs` contains unknown variables.
        """
        pass
