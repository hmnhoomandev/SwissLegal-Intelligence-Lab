from src.preprocessing import clean_text


def test_clean_text_removes_urls_and_noise():
    raw_text = "Visit https://example.com and remove #noise!"
    cleaned = clean_text(raw_text)
    assert "https" not in cleaned
    assert "noise" in cleaned
