import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from yt_api import extract_video_id

def test_extract_video_id_standard():
    url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
    video_id = extract_video_id(url)
    assert video_id == "dQw4w9WgXcQ"

def test_extract_video_id_short():
    url = "https://youtu.be/dQw4w9WgXcQ"
    video_id = extract_video_id(url)
    assert video_id == "dQw4w9WgXcQ"

def test_extract_video_id_invalid():
    url = "https://google.com"
    video_id = extract_video_id(url)
    assert video_id is None
