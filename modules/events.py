import time

import sublime
import sublime_plugin

from . import settings
from .annotation import erase_line_annotation
from .temp import cleanup

# binary representation of all ST events
NEW = 1
CLONE = 2
LOAD = 4
PRE_SAVE = 8
POST_SAVE = 16
MODIFIED = 32
SELECTION_MODIFIED = 64
ACTIVATED = 128
DEACTIVATED = 256


class EventListener(sublime_plugin.EventListener):
    """The EventListener invokes evaluation of changes on certain events.

    GitGutter mainly operates in the background by listening to events sent
    from Sublime Text. This event listener is the interface to get informed
    about user interaction to decide when to invoke an evaluation of changes
    by calling the main `git_gutter` command.
    """

    def __init__(self):
        """Initialize GitGutterEvents object."""
        self.view_events = {}


    def on_load(self, view):
        """Run git_gutter after loading, if view is valid.

        Arguments:
            view (View): The view which received the event.
        """
        pass

    def on_close(self, view):
        """Clean up the debounce dictionary.

        Arguments:
            view (View): The view which received the event.
        """
        pass

    def on_modified(self, view):
        """Run git_gutter for modified visible view.

        The `on_modified()` is called when typing into an active view and
        might be called for inactive views if the file changes on disk.

        Arguments:
            view (View): The view which received the event.
        """
        pass

    def on_clone(self, view):
        """Run git_gutter for a cloned view.

        Arguments:
            view (View): The view which received the event.
        """
        pass

    def on_post_save(self, view):
        """Run git_gutter after saving.

        Arguments:
            view (View): The view which received the event.
        """
        pass

    def on_activated(self, view):
        """Run git_gutter if the view gets activated.

        Arguments:
            view (View): The view which received the event.
        """
        pass

    def on_hover(self, view, point, hover_zone):
        """Open diff popup if user hovers the mouse over the gutter area.

        Arguments:
            view (View): The view which received the event.
            point (Point): The text position where the mouse hovered
            hover_zone (int): The context the event was triggered in
        """
        pass

    def debounce(self, view, event_id):
        """Invoke evaluation of changes after some idle time.

        Arguments:
            view (View): The view to perform evaluation for
            event_id (int): The event identifier
        """
        pass


class ViewEventListener(object):
    """The class queues and forwards view events to GitGutterCommand.

    A ViewEventListener object queues all events received from a view and
    starts a single sublime timer to forward the event to GitGutterCommand
    after some idle time. This ensures not to bloat sublime API due to dozens
    of timers running for debouncing events.
    """

    def __init__(self, view):
        """Initialize ViewEventListener object.

        Arguments:
            view (View): The view the object is created for.
        """
        self.view = view
        # view aware git gutter settings
        self.settings = settings.ViewSettings(view)
        # timer is running flag
        self.busy = False
        # a binary combination of above events
        self.events = 0
        # latest time of append() call
        self.latest_time = 0.0
        # debounce delay in milliseconds
        self.delay = 0

    def push(self, event_id):
        """Push the event to the queue and start idle timer.

        Add the event identifier to 'events' and update the 'latest_time'.
        This marks an event to be received rather than counting the number
        of received events. The idle timer is started only, if no other one
        is already in flight.

        Arguments:
            event_id (int): One of the event identifiers.
        """
        pass

    def start_timer(self, delay):
        """Run GitGutterCommand after some idle time.

        Check if no more events were received during idle time and run
        GitGutterCommand if not. Restart timer to check later, otherwise.

        Timer is stopped without calling GitGutterCommand, if a view is not
        visible to save some resources. Evaluation will be triggered by
        activating the view next time.

        Arguments:
            delay (int): The delay in milliseconds to wait until probably
                forward the events, if no other event was received in the
                meanwhile.
        """
        pass

    def is_view_visible(self):
        """Determine if the view is visible.

        Only an active view of a group is visible.

        Returns:
            bool: True if the view is visible in any window.
        """
        pass


class BlameEventListener(sublime_plugin.EventListener):
    """An EventListener to track caret movement and update blame messages."""

    def __init__(self):
        """Initialize n BlameEventListener object."""
        # last blame call
        self.latest_blame_time = 0.0
        # a dictionary with active rows of each view
        self.last_blame_row = {}

    def on_close(self, view):
        """Clean up the debounce dictionary.

        Arguments:
            view (View): The view which received the event.
        """
        pass

    def on_activated(self, view):
        """Run blame if the view is activated."""
        pass

    def on_deactivated(self, view):
        """Remove inline blame text if view is deactivated."""
        pass

    def on_modified(self, view):
        """Remove inline blame text if user starts typing."""
        pass

    def on_selection_modified(self, view):
        """Run blame if the caret moves to another row."""
        pass

    def _run_blame(self, view, force):
        """Run blame if the caret moves to another row."""
        pass
