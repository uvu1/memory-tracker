import sqlite3
from quiz import quiz_once

def main() -> None:
    print("記憶測定CLI")
    print("Enter で出題、q で終了")

    while True:
        cmd = input("\nEnter で出題 / q で終了: ").strip().lower()

        if cmd == "q":
            print("終了します。")
            break

        try:
            quiz_once()
        except KeyboardInterrupt:
            print("\n中断しました。")
        except sqlite3.Error as e:
            print(f"SQLite エラー: {e}")
            break

if __name__ == "__main__":
    main()