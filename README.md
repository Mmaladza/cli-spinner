# cli-spinner

Terminal spinners, progress bars and step trackers for Python CLI tools.

## Install

```bash
# copy spinner.py and progress.py into your project
```

## Spinner

```python
from spinner import Spinner, spin

# Context manager
with Spinner("Loading data...", theme="dots", color="cyan") as s:
    result = fetch_data()
    s.ok("Data loaded!")

# Decorator
@spin("Processing...", theme="braille")
def process():
    ...
```

### Themes: `classic`, `dots`, `braille`, `arc`, `bounce`, `arrow`
### Colors: `red`, `green`, `yellow`, `blue`, `cyan`, `white`

## Progress Bar

```python
from progress import ProgressBar

with ProgressBar(total=100, message="Uploading") as pb:
    for i in range(100):
        upload_chunk(i)
        pb.update()
```

## Steps

```python
from progress import Steps

steps = Steps(["Connect", "Authenticate", "Sync", "Done"])
steps.complete("Connect")
steps.complete("Authenticate")
steps.fail("Sync")
```
