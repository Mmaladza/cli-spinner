import sys, time


class ProgressBar:
    def __init__(self, total: int, width: int = 40, message: str = "",
                 stream=sys.stderr, fill: str = "#", empty: str = "-"):
        self.total   = total
        self.width   = width
        self.message = message
        self.stream  = stream
        self.fill    = fill
        self.empty   = empty
        self._done   = 0
        self._start  = time.monotonic()

    def update(self, n: int = 1):
        self._done = min(self._done + n, self.total)
        self._draw()

    def set(self, n: int):
        self._done = min(n, self.total)
        self._draw()

    def _draw(self):
        pct     = self._done / self.total if self.total else 0
        filled  = int(pct * self.width)
        bar     = self.fill * filled + self.empty * (self.width - filled)
        elapsed = time.monotonic() - self._start
        eta     = ""
        if self._done > 0 and self._done < self.total:
            remaining = elapsed / self._done * (self.total - self._done)
            eta = f"  ETA {remaining:.0f}s"
        self.stream.write(f"[{bar}] {pct*100:5.1f}%  {self._done}/{self.total}{eta}  {self.message}")
        self.stream.flush()
        if self._done >= self.total:
            self.stream.write("
")
            self.stream.flush()

    def __enter__(self): return self
    def __exit__(self, *_): self.set(self.total)

    def __iter__(self):
        return self

    def __next__(self):
        if self._done >= self.total: raise StopIteration
        return self


class Steps:
    """Show a checklist of named steps."""

    def __init__(self, steps: list, stream=sys.stderr):
        self.steps  = steps
        self.stream = stream
        self._done: set = set()
        self._fail: set = set()

    def complete(self, step: str):
        self._done.add(step); self._redraw()

    def fail(self, step: str):
        self._fail.add(step); self._redraw()

    def _redraw(self):
        lines = []
        for s in self.steps:
            if s in self._fail:   lines.append(f"  [X] {s}")
            elif s in self._done: lines.append(f"  [v] {s}")
            else:                 lines.append(f"  [ ] {s}")
        self.stream.write("
".join(lines) + "
")
        self.stream.flush()
