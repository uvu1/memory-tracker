from typing import Optional, Tuple
import sys
from utils import now_ms



def parse_answer_and_confidence(text: str) -> Optional[Tuple[str, int]]:
    text = text.replace("＠", "@")
    if "@" not in text:
        return None

    answer_part, confidence_part = text.rsplit("@", 1)
    answer = answer_part.strip()
    confidence_part = confidence_part.strip()

    if not answer:
        return None

    if not confidence_part.isdigit():
        return None

    confidence = int(confidence_part)
    if not (1 <= confidence <= 5):
        return None

    return answer, confidence

def read_line_with_metrics(prompt: str) -> Tuple[str, int, int, int]:
    import msvcrt

    print(prompt, end="", flush=True)

    chars = []
    backspace_count = 0
    input_started_at: Optional[int] = None

    while True:
        ch = msvcrt.getwch()

        if ch == "\x03":
            raise KeyboardInterrupt

        if ch in ("\x00", "\xe0"):
            # 矢印キーなど
            msvcrt.getwch()
            continue

        if ch in ("\r", "\n"):
            answered_at = now_ms()
            print()
            if input_started_at is None:
                input_started_at = answered_at
            return "".join(chars), input_started_at, answered_at, backspace_count

        if ch in ("\b", "\x7f"):
            if chars:
                chars.pop()
                backspace_count += 1
                sys.stdout.write("\b \b")
                sys.stdout.flush()
            continue

        if input_started_at is None:
            input_started_at = now_ms()

        chars.append(ch)
        sys.stdout.write(ch)
        sys.stdout.flush()