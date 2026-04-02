from typing import Tuple
from database import get_random_item, get_last_answered_at_ms, insert_attempt
from parse import parse_answer_and_confidence, read_line_with_metrics
from utils import now_ms, normalize_text

def ask_user_judge_correct() -> int:
    while True:
        s = input("自分で判定して、正解なら y / 不正解なら n: ").strip().lower()
        if s in ("y", "yes"):
            return 1
        if s in ("n", "no"):
            return 0
        print("y または n を入力してください。")


def ask_answer_and_confidence() -> Tuple[str, int, int, int, int]:
    while True:
        print('答えと自信度を "答え@4" の形式で入力してください。')
        line, input_started_at, answered_at, backspace_count = read_line_with_metrics("入力: ")

        parsed = parse_answer_and_confidence(line)
        if parsed is None:
            print("形式が不正です。例: りんご@4")
            continue

        answer, confidence = parsed
        return answer, confidence, input_started_at, answered_at, backspace_count


def quiz_once() -> None:
    item = get_random_item()
    if item is None:
        print("items テーブルに問題がありません。")
        return

    item_id = int(item["id"])
    question = item["question"]
    correct_answer = item["answer"]

    last_answered_at = get_last_answered_at_ms(item_id)
    asked_at = now_ms()

    print("\n--- 問題 ---")
    print(question)

    user_answer, user_confidence, input_started_at, answered_at, backspace_count = ask_answer_and_confidence()

    response_time_ms = answered_at - input_started_at
    auto_correct = 1 if normalize_text(user_answer) == normalize_text(correct_answer) else 0

    print(f"正答: {correct_answer}")
    print(f"自動一致判定: {'正解' if auto_correct == 1 else '不一致'}")

    user_judge_correct = ask_user_judge_correct()

    if last_answered_at is None:
        elapsed_since_last_attempt_sec = None
    else:
        elapsed_since_last_attempt_sec = (answered_at - last_answered_at) // 1000

    insert_attempt(
        item_id=item_id,
        asked_at=asked_at,
        input_started_at=input_started_at,
        answered_at=answered_at,
        response_time_ms=response_time_ms,
        backspace_count=backspace_count,
        user_answer=user_answer,
        user_confidence=user_confidence,
        user_judge_correct=user_judge_correct,
        auto_correct=auto_correct,
        correct_answer_snapshot=correct_answer,
        elapsed_since_last_attempt_sec=elapsed_since_last_attempt_sec,
    )

    print("\n記録しました。")
    print(f"入力開始時刻(ms): {input_started_at}")
    print(f"回答完了時刻(ms): {answered_at}")
    print(f"回答時間(ms): {response_time_ms}")
    print(f"Backspace回数: {backspace_count}")