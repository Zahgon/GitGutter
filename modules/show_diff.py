import sublime


class GitGutterShowDiff(object):
    region_names = ('deleted_top', 'deleted_bottom', 'deleted_dual',
                    'inserted', 'changed', 'untracked', 'ignored')

    def __init__(self, git_handler, status_bar):
        """Initialize GitGutterShowDiff object."""
        self.git_handler = git_handler
        self.status_bar = status_bar
        self._line_height = 0
        self._minimap_size = 1
        self._mini_diff = False
        # True if diff is running
        self._busy = False

    def __del__(self):
        """Delete GitGutterShowDiff object.

        Clear all output to prevent zombies if the plugin is disabled.
        """
        self.clear()

    def clear(self):
        """Remove all gutter icons and status messages."""
        pass

    def run(self):
        """Run diff and update gutter icons and status message."""
        pass

    def _check_ignored_or_untracked(self, contents):
        """Check diff result and invoke gutter and status message update.

        Arguments:
            contents (tuble): The result of git_handler.diff(), with the
                information about the modifications of the file.
                Scheme: (first, last, [inserted], [modified], [deleted])
        """
        pass

    def _update_ui(self, contents):
        """Update gutter icons for modified files.

        Arguments:
            contents (tuble): The result of git_handler.diff(), with the
                information about the modifications of the file.
                Scheme: (first, last, [inserted], [modified], [deleted])
        """
        pass

    def _update_status(self, file_state, contents):
        """Update status message.

        Arguments:
            file_state (string): The git status of the open file.
            contents (tuble): The result of git_handler.diff(), with the
                information about the modifications of the file.
                Scheme: (first, last, [inserted], [modified], [deleted])
        """
        pass

    def _contents_to_regions(self, contents):
        """Convert the diff contents to gutter regions.

        The returned tuple has the same format as `region_names`.

        As a line can hold only on gutter icon the 'deleted' lines are split
        into three different regions depending on the surrounding line states,
        first. All other lines are mapped normally.

        Arguments:
            contents (tuple): The result of git_handler.diff(), with the
                information about the modifications of the file.
                Scheme: (first, last, [inserted], [modified], [deleted])
        """
        pass

    def _get_modified_region(self, first_line, last_line):
        """Create a list of all line start points in the modified Region.

        A modified region contains all lines from the first found diff up to
        the last one.

        Note:
            The points are calculated directly on the buffer string as
            view.lines(...) takes up to 3 times longer, what hurts especially
            with larger files.

        Arguments:
            first_line(int): The line to start reading with
            last_line(int): The line to stop reading with

        Returns:
            list: The list of text positions of each line start
        """
        pass

    def _get_protected_regions(self):
        """Create a list of line start points of all protected lines.

        A protected region describes a line which is occupied by a higher prior
        gutter icon which must not be overwritten by GitGutter.

        Returns:
            frozenset: A list of protected lines' start points.
        """
        pass

    def _deleted_lines_to_regions(self, first_line, lines, lines_regions, protected):
        """Convert the list of deleted lines' numbers to three deleted regions.

        Arguments:
            first_line (int): The line number hold by lines_region[0]
            lines (list): The list of line numbers to add gutter icons to
            lines_regions(dict): A map used to translate lines to regions
            protected(list): The list of line start points to exclude
        """
        pass

    def _lines_to_regions(self, first_line, lines, lines_regions, protected):
        """Convert the list of line numbers to regions.

        Arguments:
            first_line (int): The line number hold by lines_region[0]
            lines (list): The list of line numbers to add gutter icons to
            lines_regions(dict): A map used to translate lines to regions
            protected(list): The list of line start points to exclude
        """
        pass

    def _bind_files(self, event):
        """Add gutter icons to each line in the view.

        The regions are calculated directly on the buffer string as
        view.lines(...) takes up to 3 times longer, what hurts especially
        with larger files.

        Arguments:
            event (string): The element of self.region_names to bind
        """
        pass

    def _bind_regions(self, event, regions):
        """Add gutter icons to all lines defined by their regions.

        Arguments:
            event (string): The element of self.region_names to bind
            regions(list): A list of sublime.Region objects to add icons to.
        """
        pass

    def _clear_regions(self, exclude=[]):
        """Remove all gutter icons.

        Arguments:
            exclude (string): The self.region_name not to clear.
        """
        pass

    def _icon_path(self, event):
        """Built the full path to the icon to show for the event.

        Arguments:
            event (string): The element of self.region_names to bind
        """
        pass
