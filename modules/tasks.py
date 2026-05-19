import traceback

from queue import Empty
from queue import Queue
from threading import Thread

from .promise import Promise


class Task(object):

    """
    Task runs a python function `target` when called.
    """

    def __init__(self, target, *args, **kwargs):
        """Initialize the Task object."""
        self.target = target
        self.args = args
        self.kwargs = kwargs



class TaskQueue(Thread):

    """
    A background thread to start all queued processes one after another.
    """

    def __init__(self):
        super().__init__(daemon=True)
        self.queue = Queue()
        self.active_task = None
        self.running = False

    def __del__(self):
        self.running = False

    def execute(self, task):
        self.queue.put(task)





_tasks = TaskQueue()
_tasks.start()




def execute_async(func, *args, **kwargs):
    return Promise(lambda resolve_fn: _tasks.execute(
        Task(func, resolve_fn, *args, **kwargs)))


