def is_valid_wikipedia_url(url: str) -> bool:
    return isinstance(url, str) and "wikipedia.org/wiki/" in url
