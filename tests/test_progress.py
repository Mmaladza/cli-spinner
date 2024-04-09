import io
from progress import ProgressBar

def test_progress_bar():
    buf = io.StringIO()
    pb  = ProgressBar(total=10, width=10, stream=buf)
    pb.update(5)
    output = buf.getvalue()
    assert "50.0%" in output
    pb.update(5)
    output = buf.getvalue()
    assert "100.0%" in output

def test_progress_bar_context():
    buf = io.StringIO()
    with ProgressBar(total=3, stream=buf) as pb:
        pb.update(1); pb.update(1)
    assert "100.0%" in buf.getvalue()
