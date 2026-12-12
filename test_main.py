from main import LINE


def test_line() -> None:
    assert 1 <= len(LINE) <= 240 and LINE.strip()
    assert "\n" not in LINE and "\r" not in LINE
    assert "crisper drawer" in LINE and "tug-of-war" in LINE
