import re
from urllib.parse import urlparse

_HTML_TAG_RE = re.compile(r"<[^>]+>")
_CONTROL_CHAR_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")
_WHITESPACE_RE = re.compile(r"\s+")


def extract_domain(url: str) -> str:
    try:
        return (urlparse(url).hostname or "").lower()
    except Exception:
        return ""


def is_domain_allowed(
    url: str,
    allowed_domains: list[str] | None = None,
    blocked_domains: list[str] | None = None,
) -> bool:
    domain = extract_domain(url)
    if not domain:
        return False

    if blocked_domains:
        for blocked in blocked_domains:
            b = blocked.strip().lower()
            if b and (domain == b or domain.endswith(f".{b}")):
                return False

    if allowed_domains:
        for allowed in allowed_domains:
            a = allowed.strip().lower()
            if a and (domain == a or domain.endswith(f".{a}")):
                return True
        return False

    return True


def sanitize_text(text: str, max_chars: int = 600) -> str:
    if not text:
        return ""
    cleaned = _HTML_TAG_RE.sub(" ", text)
    cleaned = _CONTROL_CHAR_RE.sub("", cleaned)
    cleaned = _WHITESPACE_RE.sub(" ", cleaned).strip()
    if len(cleaned) > max_chars:
        cleaned = cleaned[: max_chars - 3].rstrip() + "..."
    return cleaned
