import sys, time, threading, itertools


THEMES = {
    "classic":  ["|", "/", "-", "\\"],
    "dots":     [".", "..", "...", "...."],
    "braille":  ["⠁", "⠂", "⠄", "⡀", "⢀", "⠠", "⠐", "⠈"],
    "arc":      ["◜", "◝", "◞", "◟"],
    "bounce":   ["[.  ]", "[ . ]", "[  .]", "[ . ]"],
    "arrow":    ["←", "↑", "→", "↓"],
}

COLORS = {
    "red":    "[31m", "green":  "[32m",
    "yellow": "[33m", "blue":   "[34m",
    "cyan":   "[36m", "white":  "[37m", "reset": "[0m",
}


def colored(text, color):
    if not sys.stderr.isatty(): return text
    return COLORS.get(color, "") + text + COLORS["reset"]


class Spinner:
    def __init__(self, message: str = "", delay: float = 0.1,
                 theme: str = "classic", color: str = "cyan", stream=sys.stderr):
        self.message  = message
        self.delay    = delay
        self.frames   = THEMES.get(theme, THEMES["classic"])
        self.color    = color
        self.stream   = stream
        self._running = False
        self._thread  = None

    def _spin(self):
        for frame in itertools.cycle(self.frames):
            if not self._running: break
            f = colored(frame, self.color)
            self.stream.write(f"{f} {self.message}")
            self.stream.flush()
            time.sleep(self.delay)
        self.stream.write("" + " " * (len(self.message) + 6) + "")
        self.stream.flush()

    def start(self):
        self._running = True
        self._thread  = threading.Thread(target=self._spin, daemon=True)
        self._thread.start()
        return self

    def stop(self, final_message: str = ""):
        self._running = False
        if self._thread: self._thread.join()
        if final_message:
            self.stream.write(f"{final_message}
"); self.stream.flush()

    def ok(self,   msg=""): self.stop(colored("v", "green")   + f" {msg or self.message}")
    def fail(self, msg=""): self.stop(colored("X", "red")     + f" {msg or self.message}")
    def warn(self, msg=""): self.stop(colored("!", "yellow")  + f" {msg or self.message}")

    def __enter__(self): return self.start()
    def __exit__(self, exc_type, *_):
        if exc_type: self.fail()
        else: self.ok()


def spin(message: str, theme: str = "classic", color: str = "cyan"):
    import functools
    def decorator(fn):
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            with Spinner(message, theme=theme, color=color):
                return fn(*args, **kwargs)
        return wrapper
    return decorator
