import functools
import threading


class PromiseError(Exception):
    """A failed Promise is to be resolved with this PromiseError.

    Normal errors and exceptions can't be catched by the applicaiton due to
    multithreading. Therefore a function should return PromiseError to indicate
    a failure to be handled by `.then()`
    """
    pass


class Promise(object):
    """A simple implementation of the Promise specification.

    See: https://promisesaplus.com

    Promise is in essence a syntactic sugar for callbacks. Simplifies passing
    values from functions that might do work in asynchronous manner.

    Example usage:

      * Passing return value of one function to another:

        def do_work_async(resolve):
            # "resolve" is a function that, when called with a value, resolves
            # the promise with provided value and passes the value to the next
            # chained promise.
            resolve(111)  # Can be invoked asynchronously.

        def process_value(value):
            assert value === 111

        Promise(do_work_async).then(process_value)

      * Returning Promise from chained promise:

        def do_work_async_1(resolve):
            # Compute value asynchronously.
            resolve(111)

        def do_work_async_2(resolve):
            # Compute value asynchronously.
            resolve(222)

        def do_more_work_async(value):
            # Do more work with the value asynchronously. For the sake of this
            # example, we don't use 'value' for anything.
            assert value === 111
            return Promise(do_work_async_2)

        def process_value(value):
            assert value === 222

        Promise(do_work_async_1).then(do_more_work_async).then(process_value)
    """

    def __init__(self, executor):
        """Initialize Promise object.

        Arguments:
            executor: A function that is executed immediately by this Promise.
            It gets passed a "resolve" function. The "resolve" function, when
            called, resolves the Promise with the value passed to it.
        """
        self.value = None
        self.resolved = False
        self.mutex = threading.Lock()
        self.callbacks = []
        self._invoke_executor(executor)

    @classmethod
    def resolve(cls, resolve_value=None):
        """Immediatelly resolve a Promise.

        Convenience function for creating a Promise that gets immediately
        resolved with the specified value.

        Arguments:
            resolve_value: The value to resolve the promise with.
        """

        return cls(executor)

    def then(self, callback):
        """Create a new promise and chain it with this promise.

        When this promise gets resolved, the callback will be called with the
        value that this promise resolved with.

        Returns a new promise that can be used to do further chaining.

        Arguments:
            callback: The callback to call when this promise gets resolved.
        """
        pass


    def _do_resolve(self, new_value):
        # No need to block as we can't change from resolved to unresolved.
        if self.resolved:
            raise RuntimeError(
                "cannot set the value of an already resolved promise")
        with self.mutex:
            self.value = new_value
            for callback in self.callbacks:
                callback(new_value)
            self.resolved = True



