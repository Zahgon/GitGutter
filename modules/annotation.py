import sublime

from . import templates

__all__ = [
    "erase_line_annotation",
    "GitGutterLineAnnotation"
]


class SimpleLineAnnotationTemplate(object):
    """A simple template class with the same interface as jinja2's one."""

    TEMPLATE = '⟢ {line_author} ({line_author_age}) · {line_summary}'

    # a list of variables used by this template
    variables = frozenset(['line_author', 'line_author_age', 'line_summary'])

    @classmethod
    def render(cls, kwargs):
        """Render line annotation using a static template.

        Arguments:
            kwargs (dict):
                The dictionary with the information about the blame, which are
                provided as variables for the message template.

        Returns:
            string: The formatted annotation message.
        """
        pass


class GitGutterLineAnnotationST3(object):

    # the html template to use to render the blame phantom
    HTML_TEMPLATE = """
    <body id="gitgutter-line-annotation">
        <style>
            html, body {{
                background-color: transparent;
                color: {foreground};
                font-style: {font_style};
                margin: 0;
                padding: 0;
            }}
            body {{
                font-size: 0.85rem;
                margin-left: {padding};
            }}
            a {{
                color: {foreground};
                text-decoration: none;
            }}
        </style>
        {text}
    </body>
    """

    def __init__(self, view, settings):
        """Initialize GitGutterLineAnnotation object."""
        # the sublime.View the status bar is attached to
        self.view = view
        # the settings.ViewSettings object which stores GitGutter' settings
        self.settings = settings
        # initialize the jinja2 template
        self.template = None

    def is_enabled(self):
        """Check if blame phantom text is enabled.

        Note:
            Keep disabled if `draw_centered` is True because ST3176 does not
            place the phantom to the correct place then.

        Returns:
            bool: True if blame phantom text is enabled, False otherwise.
        """
        pass

    def update(self, row, **kwargs):
        """Add a git blame phantom text to the end of the current line.

        Arguments:
            row (int):
                The text row to add the phantom text to.
            kwargs (dict):
                The dictionary with the information about the blame, which are
                provided as variables for the message template.
        """
        pass



class GitGutterLineAnnotationST4(object):

    # the html template to use to render the blame phantom
    HTML_TEMPLATE = """
    <body id="gitgutter-line-annotation">
        <style>
            html, body {{
                background-color: var(--background);
                color: {foreground};
                font-style: {font_style};
                margin: 0;
                padding: 0;
            }}
            body {{
                font-size: 0.85rem;
            }}
            a {{
                color: {foreground};
                text-decoration: none;
            }}
        </style>
        {text}
    </body>
    """

    def __init__(self, view, settings):
        """Initialize GitGutterLineAnnotation object."""
        # the sublime.View the status bar is attached to
        self.view = view
        # the settings.ViewSettings object which stores GitGutter' settings
        self.settings = settings
        # initialize the jinja2 template
        self.template = None

    def is_enabled(self):
        """Check if blame phantom text is enabled.

        Note:
            Keep disabled if `draw_centered` is True because ST3176 does not
            place the phantom to the correct place then.

        Returns:
            bool: True if blame phantom text is enabled, False otherwise.
        """
        pass

    def update(self, row, **kwargs):
        """Add a git blame phantom text to the end of the current line.

        Arguments:
            row (int):
                The text row to add the phantom text to.
            kwargs (dict):
                The dictionary with the information about the blame, which are
                provided as variables for the message template.
        """
        pass



if int(sublime.version()) >= 4000:
    def erase_line_annotation(view):
        view.erase_regions('git_gutter_line_annotation')

    class GitGutterLineAnnotation(GitGutterLineAnnotationST4):
        pass

else:
    def erase_line_annotation(view):
        view.erase_phantoms('git_gutter_line_annotation')

    class GitGutterLineAnnotation(GitGutterLineAnnotationST3):
        pass
