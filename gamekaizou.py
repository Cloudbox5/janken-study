from time import sleep

from game import (
    COMPUTER_WINS,
    DRAW_CODE,
    EXIT_CODE,
    WIN_CODE,
    janken_game,
)


TARGET_WINS = 3
INVALID_MODE_MESSAGE = "\n無効な入力です。1から4の数字を入力してください."


def threeroop(show_computer_hand: bool = True) -> None:
    """プレイヤーが3勝するまでじゃんけんを繰り返す。"""
    wins = 0
    while wins < TARGET_WINS:
        result = janken_game(show_computer_hand=show_computer_hand)
        if result == EXIT_CODE:
            print("ゲームを終了します。")
            return
        if result == WIN_CODE:
            wins += 1
        if wins == TARGET_WINS:
            print("おめでとうございます！ゲームクリアです。")
            return
        print(f"現在の勝利数: {wins}。あと{TARGET_WINS - wins}回勝利でゲームクリアです。")


def rooplay() -> None:
    """Nを入力するまでじゃんけんを繰り返す。"""
    while True:
        result = janken_game()
        if result == EXIT_CODE:
            print("ゲームを終了します。")
            return
        if result is None:
            continue
        if input("もう一度プレイしますか? (y/n): ").strip().lower() != "y":
            print("ゲームを終了します。")
            return


def play() -> None:
    """1回だけプレイして終了する。"""
    janken_game()
    print("ゲームを終了します。")


def comthreep() -> None:
    """プレイヤーかコンピューターが3勝するまで続ける。"""
    player_wins = 0
    computer_wins = 0
    round_number = 1
    print(
        "このモードはあなたもしくはコンピューターが3勝するまで終わりません。"
        "\nでは、始めましょう。"
    )
    sleep(0.4)
    print("準備はよろしいです。")

    while player_wins < TARGET_WINS and computer_wins < TARGET_WINS:
        print(f"Round{round_number}")
        result = janken_game()
        if result == EXIT_CODE:
            print("ゲームを終了します。")
            return

        # 無効な入力ではラウンド番号や勝敗数を進めない。
        if result not in (WIN_CODE, COMPUTER_WINS, DRAW_CODE):
            continue
        if result == WIN_CODE:
            player_wins += 1
        elif result == COMPUTER_WINS:
            computer_wins += 1

        if player_wins >= TARGET_WINS or computer_wins >= TARGET_WINS:
            break

        round_number += 1
        print(
            f"現在の勝利数は、\nコンピューター{computer_wins}勝、\n"
            f"あなた{player_wins}勝です。\nがんばってください!\n"
            f"Round{round_number}"
        )
        sleep(0.18)

    if player_wins >= TARGET_WINS:
        print("あなたの勝利ですね")
    else:
        print("あなたは敗北者です。")


def select_mode() -> int:
    """有効なゲームモードを確認して返す。"""
    while True:
        try:
            choice = int(
                input(
                    "\nじゃんけんモードを選択してください:\n"
                    "1: 勝利数3回で終了\n"
                    "2: Nを入力するまで繰り返す\n"
                    "3: 1回だけプレイ\n"
                    "4: コンピュータかプレイヤーが3勝するまで繰り返す\n"
                    "選択肢 (1-4): "
                ).strip()
            )
        except ValueError:
            print(INVALID_MODE_MESSAGE)
            continue

        if choice not in (1, 2, 3, 4):
            print(INVALID_MODE_MESSAGE)
            continue

        print(f"\nOK、あなたの選択は {choice} です。これでよろしいですか？")
        if input("y/n : ").strip().lower() == "y":
            return choice
        print("\n選択をキャンセルしました。もう一度選んでください。")


def show_computer_hand_select() -> bool:
    """コンピューターの手を表示するか確認して返す。"""
    while True:
        answer = input(
            "\nコンピューターの手を表示しますか？"
            "今のところ、この設定は1のモードのみに適用されます。(y/n): "
        ).strip().lower()
        if answer not in ("y", "n"):
            print("無効な入力です。yかnを入力してください。")
            continue

        show_hand = answer == "y"
        visibility = "見えます" if show_hand else "見えません"
        confirmation = input(
            f"\nコンピューターの手は{visibility}。よろしいですか？\n(y/n): "
        ).strip().lower()
        if confirmation == "y":
            return show_hand
        print("選択をキャンセルしました。もう一度選んでください。")


def main() -> None:
    choice = select_mode()
    show_hand = show_computer_hand_select()
    handlers = {
        1: lambda: threeroop(show_hand),
        2: rooplay,
        3: play,
        4: comthreep,
    }
    handlers[choice]()


if __name__ == "__main__":
    main()
