import time

def now_ms() -> int:
    return int(time.time() * 1000)

def normalize_text(text: str) -> str:
    return text.strip().lower()