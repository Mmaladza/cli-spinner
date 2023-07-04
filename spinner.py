import sys, time, threading, itertools


class Spinner:
    FRAMES = ["\\", "|", "/", "-"]

    def __init__(self, message: str = "", delay: float = 0.1, stream=sys.stderr):
        self.message = message
        self.delay   = delay
        self.stream  = stream
        self._thread  = None
        self._running = False

    def _spin(self):
        for frame in itertools.cycle(self.FRAMES):
            if not self._running: break
            self.stream.write(f"{frame} {self.message}")
            self.stream.flush()
            time.sleep(self.delay)
        self.stream.write("" + " " * (len(self.message) + 4) + "")
        self.stream.flush()

    def start(self):
        self._running = True
        self._thread  = threading.Thread(target=self._spin, daemon=True)
        self._thread.start()
        return self

    def stop(self):
        self._running = False
        if self._thread: self._thread.join()

    def __enter__(self): return self.start()
    def __exit__(self, *_): self.stop()


def spin(message: str, delay: float = 0.1):
    """Decorator that shows a spinner while the function runs."""
    import functools
    def decorator(fn):
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            with Spinner(message, delay):
                return fn(*args, **kwargs)
        return wrapper
    return decorator
