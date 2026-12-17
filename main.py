
from rich.console import Console
from engine import Match, ROUNDS, TIME_LIMIT
from storage import QuestionBank, ScoreBoard
from log_text import setup_logging, logger
import time
import json


setup_logging()
console = Console()


def hand_over(player):
    console.clear()
    console.print(f"\n[bold magenta]نوبت {player} است[/bold magenta]")
    console.print("بازیکن قبلی لطفا نگاه نکند")
    input("\nوقتی آماده‌ای Enter را بزن: ")


def ask(player, question, round_no):
    console.clear()
    console.print(f"[bold cyan]راند {round_no} از {ROUNDS}[/bold cyan]")
    console.print(f"\n[bold yellow]نوبت {player}[/bold yellow] - {TIME_LIMIT}")
    console.print(f"\n{question.text}")

    for letter, option in zip("ABCD", question.options):
        console.print(f"[bold]{letter})[/bold] {option}")

    start = time.time()
    choice = input("\nجواب تو (A-D): ")
    elapsed = time.time() - start

    return choice, elapsed


def show_round_result(match, results, question):
    """نمایش نتیجه راند و تابلوی امتیاز"""

    console.clear()
    console.print(f"[bold]نتیجه راند {match.round}[/bold]")

    console.print(
        f"\nجواب درست: [bold green]"
        f"{question.correct}) {question.correct_text()}"
        f"[/bold green]\n"
    )

    for player in match.players:
        result = results[player]
        choice, elapsed = match.answer_of(player)

        if result.status == "correct":
            mark = "[bold green]درست[/bold green]"

        elif result.status == "too_late":
            mark = "[bold red]دیر شد[/bold red]"

        else:
            mark = "[bold red]غلط[/bold red]"

        console.print(
            f"{player}: {choice.strip().upper()} {mark}"
            f" ({elapsed:.1f} ثانیه) -> [bold]+{result.points}[/bold]"
        )

    console.print("\n[bold cyan]تابلوی امتیاز:[/bold cyan]")

    for player in match.players:
        console.print(
            f"{player}: [bold]{match.score_of(player)}[/bold]"
        )

    input("\nEnter برای راند بعد...")


def show_leaderboard(board: ScoreBoard):
    """نمایش رده‌بندی همه مسابقه‌ها"""

    console.print("\n[bold cyan]🏅 رده‌بندی کل[/bold cyan]")

    if board.is_empty():
        console.print("هنوز هیچ مسابقه‌ای ثبت نشده.")
        return

    for rank, (name, stat) in enumerate(board.top(5), start=1):
        console.print(
            f"{rank}) [bold]{name}[/bold] — "
            f"{stat['wins']} برد، {stat['points']} امتیاز"
        )


def show_fainal(match):
    """نمایش نتیجه نهایی بازی"""

    console.clear()

    winner = match.winner()

    if winner is None:
        console.print(
            "\n[bold yellow]مساوی شد! هیچ‌کس نباخت.[/bold yellow]"
        )

    else:
        console.print(f"\n[bold yellow]برنده: {winner}[/bold yellow]")

    console.print("\n[bold cyan]امتیاز نهایی:[/bold cyan]")

    for player in match.players:
        console.print(
            f"{player}: [bold]{match.score_of(player)}[/bold]"
        )


def main():

    try:
        # ساخت بانک سؤال و جدول امتیازات
        question_bank = QuestionBank()
        board = ScoreBoard()

        logger.info("Quiz Battle application started")

        console.print("[bold cyan]Quiz Battle[/bold cyan]\n")

        console.print(
            f"[dim]بانک سؤال: {question_bank.count()} سؤال[/dim]\n"
        )

        show_leaderboard(board)

        console.print()

        name1 = input("نام بازیکن اول: ").strip()
        name2 = input("نام بازیکن دوم: ").strip()

        match = Match(
            name1,
            name2,
            question_bank.pick(ROUNDS)
        )

        logger.info("Match started: %s vs %s", name1, name2)

        # اجرای راندهای بازی
        while not match.is_over():

            question = match.start_round()

            for index, player in enumerate(match.players):

                if index == 1:
                    hand_over(player)

                choice, elapsed = ask(
                    player,
                    question,
                    match.round
                )

                match.submit(player, choice, elapsed)

            result = match.resolve_round()

            show_round_result(match, result, question)

        # نمایش نتیجه نهایی
        show_fainal(match)

        # ذخیره نتیجه مسابقه
        board.record(
            match.winner(),
            match.players[0],
            match.score_of(match.players[0]),
            match.players[1],
            match.score_of(match.players[1])
        )

        show_leaderboard(board)

        logger.info("Match finished successfully")

   
    except json.JSONDecodeError:
        logger.exception("Invalid JSON file")

        console.print(
            "[bold red]خطا: محتوای فایل JSON نامعتبر است![/bold red]"
        )

    except PermissionError:
        logger.exception("File permission error")

        console.print(
            "[bold red]خطا: اجازه دسترسی به فایل وجود ندارد![/bold red]"
        )

    except KeyboardInterrupt:
        logger.warning("Game interrupted by user")

        console.print(
            "\n[yellow]بازی توسط کاربر متوقف شد.[/yellow]"
        )

    except Exception:
        logger.exception("Unexpected error occurred")

        console.print(
            "[bold red]خطای غیرمنتظره‌ای رخ داد![/bold red]"
        )

    finally:
        logger.info("Quiz Battle application ended")


if __name__ == "__main__":
    main()
