import random as joshu
import time
from enum import IntEnum


class Hand(IntEnum):
    GU = 1
    CHOKI = 2
    PA = 3


JANKEN: dict[str, int] = {
    "グー": Hand.GU,
    "チョキ": Hand.CHOKI,
    "パー": Hand.PA,
}
EXIT_CODE = 9
COMPUTER_WINS = 8
DRAW_CODE = 7
WIN_CODE = 1

OUTCOME_MESSAGES = {
    0: ("あいこです。", 3, DRAW_CODE),
    2: ("あなたの勝ちです。", 1, WIN_CODE),
    1: ("あなたの負けです。", 2, COMPUTER_WINS),
}
CONSOLATION_QUESTIONS = {
    1: "負けたいですか？",
    2: "勝ちたいですか？",
    3: "あいこなんて面白くないですか？",
}


def sleep_exit() -> None:
    """「それとも」を1文字ずつ表示する演出。"""
    for character in "それとも":
        time.sleep(1)
        print(character)
    time.sleep(0.2)


def exit_game(flag: int = 1) -> None:
    """結果に合わせたメッセージを表示する。"""
    question = CONSOLATION_QUESTIONS.get(flag)
    if question is None:
        return

    print("あなたは悔しいですか？")
    sleep_exit()
    print(question)
    print("それなら、もう一度挑戦してみましょう。")


def janken_game(show_computer_hand: bool = False) -> int | None:
    """じゃんけんを1回行い、勝敗コードか終了コードを返す。"""
    computer_hand, computer_value = joshu.choice(tuple(JANKEN.items()))
    if show_computer_hand:
        print(f"コンピュータの手は: {computer_hand}")

    print("只今より、じゃんけんを開始します。")
    print("1: グー, 2: チョキ, 3: パー")
    print("じゃんけんの手を入力してください。")

    raw_input = input("あなたの手を選んでください（1-3）: ")
    if raw_input.strip().lower() == "n":
        return EXIT_CODE

    try:
        user_value = int(raw_input.strip())
    except ValueError:
        print("無効な入力です。1から3の数字を入力してください。")
        return None

    if user_value not in JANKEN.values():
        print("無効な入力です。1から3の数字を入力してください。")
        return None

    result = (user_value - computer_value) % len(Hand)
    message, outcome_flag, return_code = OUTCOME_MESSAGES[result]
    print(message)
    exit_game(outcome_flag)
    return return_code


if __name__ == "__main__":
    janken_game()
