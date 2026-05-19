import os.path
import sublime

from .utils import PLATFORM


def get(key, default=None):
    """Get a value from GitGutter.sublime-settings.

    This function provides secure access to the package settings by loading
    the settings file on demand.

    Arguments:
        key (string): The setting to read.
        default (any): The value to return if 'key' is not available.

    Returns:
        any: The value from settings file if loaded and key exists or the
            default value provided from the caller.
    """
    try:
        settings = get.settings
    except AttributeError:
        settings = sublime.load_settings('GitGutter.sublime-settings')
        get.settings = settings
    return settings.get(key, default)


class ViewSettings(object):
    """The class provides a layer to merge view and package settings.

    The ViewSettings class provides a common interface to support
    view or project based GitGutter settings. All settings found in the
    GitGutter.sublime-settings file can be placed in Preferences or the
    settings of a *.sublime-project file as well by simply prepending the
    'git_gutter_'. This even allows temporary changes for single views.

    Note:
        The only exception is 'git_binary' setting, which is NOT prefixed.
        It is searched in all settings files as 'git_binary'.

    Example:
        GitGutter.sublime-settings
        {
            show_in_minimap: 3
        }

        Preferences.sublime-settings
        {
            git_gutter_show_in_minimap: 3
        }

        Project.sublime-project
        {
            ...
            settings:
            {
                ...
                git_gutter_show_in_minimap: 3
                ...
            }
        }
    """

    # The built in themes path
    _PACKAGE_THEMES = 'Packages/GitGutter/themes'
    # A map to translate between settings and git arguments
    _IGNORE_WHITESPACE = {
        'none': '',
        'cr': '--ignore-cr-at-eol',
        'eol': '--ignore-space-at-eol',
        'space': '-b',
        'all': '-w'
    }
    # A map to translate between settings and git arguments
    _DIFF_ALGORITHM = {
        'minimal': '--minimal',
        'patience': '--patience',
        'histogram': '--histogram'
    }

    def __init__(self, view):
        """Initialize a ViewSettings object.

        Arguments:
            view (View): The view object whose settings to attach to
                the created ViewSettings object.
        """
        # view settings object
        self._settings = view.settings()
        # cached theme path to reduce calls of find_resources
        self._theme_path = ''

    def get(self, key, default=None):
        """Get a setting from attached view or GitGutter settings.

        Arguments:
            key (string): The setting to read.
            default (any): The default value to return if the setting does
                not exist in the view or GitGutter settings.

        Returns:
            any: The read value or default.
        """
        result = self._settings.get('git_gutter_' + key)
        if result is not None:
            return result
        return get(key, default)

    @property
    def show_in_minimap(self):
        """The appropiatly limited show_in_minimap setting."""
        pass

    @property
    def theme_path(self):
        """Read 'theme' setting and return path to gutter icons."""
        pass

    @property
    def git_binary(self):
        """Return the git executable path from settings or just 'git'.

        Try to get the absolute git executable path from any of the settings
        files (view/project/user/gitgutter). If none is set just return 'git'
        and let subprocess.POpen use the PATH environment variable to find the
        executable path on its own.

        Returns:
            string: Absolute path of the git executable from settings or 'git'.
        """
        pass

    @property
    def ignore_whitespace(self):
        """The git ignore whitespace command line argument from settings."""
        pass

    @property
    def diff_algorithm(self):
        """The git diff algorithm command line argument from settings.

        Returns:
            string:
                One of (--minimal, --patience, --histogram)
                or None if setting is invalid.
        """
        pass
