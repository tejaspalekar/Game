import random
import os
import time

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

CHOICES = ["Rock", "Paper", "Scissors"]

ART = {
    "Rock": [
        "    _______    ",
        "---'   ____)   ",
        "      (_____)  ",
        "      (_____)  ",
        "      (____)   ",
        "---.__(___)    ",
    ],
    "Paper": [
        "    _______    ",
        "---'   ____)__ ",
        "          ____)",
        "          ___) ",
        "         __)   ",
        "---.__(___)    ",
    ],
    "Scissors": [
        "    _______    ",
        "---'   ____)__ ",
        "          ____)",
        "       __)     ",
        "      (__      ",
        "---.__(___)    ",
    ],
}

EMOJI = {"Rock": "✊", "Paper": "✋", "Scissors": "✌"}

OUTCOMES = {
    ("Rock",     "Scissors"): "win",
    ("Paper",    "Rock"):     "win",
    ("Scissors", "Paper"):    "win",
    ("Rock",     "Paper"):    "lose",
    ("Scissors", "Rock"):     "lose",
    ("Paper",    "Scissors"): "lose",
}

W = 58

def border():   return "╔" + "═" * W + "╗"
def border_b(): return "╚" + "═" * W + "╝"
def divider():  return "╠" + "═" * W + "╣"
def row(text=""):
    return "║ " + text.center(W - 2) + " ║"
def row_l(text=""):
    return "║ " + text.ljust(W - 2) + " ║"

def print_banner():
    print(border())
    print(row())
    print(row("✊  R O C K · P A P E R · S C I S S O R S  ✌"))
    print(row("Play against the computer · Track your score"))
    print(row())
    print(border_b())

def print_score(wins, losses, draws):
    print(divider() if False else "╔" + "═" * W + "╗")
    print(row(f"SCORE  ·  ✅ Wins: {wins}   ❌ Losses: {losses}   🤝 Draws: {draws}"))
    print("╚" + "═" * W + "╝")

def print_choices_menu():
    print("╔" + "═" * W + "╗")
    print(row("Choose your move:"))
    print(row("  [1] ✊ Rock      [2] ✋ Paper      [3] ✌  Scissors"))
    print(row("  [Q] Quit         [S] Show stats"))
    print("╚" + "═" * W + "╝")

def side_by_side(player_choice, cpu_choice):
    p_art = ART[player_choice]
    c_art = ART[cpu_choice]
    col_w = 22

    print("╔" + "═" * W + "╗")
    print(row(f"  YOU  {EMOJI[player_choice]}   vs   {EMOJI[cpu_choice]}  CPU"))
    print("║" + " " * W + "║")
    for p_line, c_line in zip(p_art, c_art):
        gap = W - col_w * 2 - 2
        line = " " + p_line.ljust(col_w) + " " * gap + c_line.ljust(col_w) + " "
        print("║" + line + "║")
    print("║" + " " * W + "║")

def print_result(result, player, cpu):
    msgs = {
        "win":  f"  🎉 {player} beats {cpu} — YOU WIN!",
        "lose": f"  💀 {cpu} beats {player} — YOU LOSE!",
        "draw": f"  🤝 Both chose {player} — IT'S A DRAW!",
    }
    bars = {"win": "═", "lose": "─", "draw": "┄"}
    print(row(msgs[result]))
    print("╚" + bars.get(result, "═") * W + "╝")

def print_stats(wins, losses, draws):
    total = wins + losses + draws
    wr = (wins / total * 100) if total else 0
    bar_total = W - 20
    filled = int(wr / 100 * bar_total)
    bar = "█" * filled + "░" * (bar_total - filled)
    print("╔" + "═" * W + "╗")
    print(row("STATISTICS"))
    print(row())
    print(row_l(f"  Total games  : {total}"))
    print(row_l(f"  Wins         : {wins}"))
    print(row_l(f"  Losses       : {losses}"))
    print(row_l(f"  Draws        : {draws}"))
    print(row_l(f"  Win rate     : {wr:.1f}%"))
    print(row())
    print(row_l(f"  [{bar}] {wr:.0f}%"))
    print(row())
    print("╚" + "═" * W + "╝")

def animate_thinking():
    frames = ["  Computer is thinking .  ",
              "  Computer is thinking .. ",
              "  Computer is thinking ..."]
    for _ in range(6):
        for f in frames:
            print(f"\r{f}", end="", flush=True)
            time.sleep(0.12)
    print()

def main():
    wins = losses = draws = 0
    history = []

    clear()
    print_banner()
    time.sleep(0.6)

    while True:
        clear()
        print_banner()
        print_score(wins, losses, draws)
        print()
        print_choices_menu()
        print()

        inp = input("  Your move: ").strip().lower()

        if inp in ("q", "quit", "exit"):
            clear()
            print_banner()
            print_stats(wins, losses, draws)
            print()
            print("  Thanks for playing! Stay sharp. 👊\n")
            break

        if inp in ("s", "stats"):
            clear()
            print_banner()
            print_stats(wins, losses, draws)
            input("\n  Press Enter to continue...")
            continue

        if inp in ("1", "rock",     "r"): player = "Rock"
        elif inp in ("2", "paper",  "p"): player = "Paper"
        elif inp in ("3", "scissors","s","sc"): player = "Scissors"
        else:
            print("\n  ⚠  Invalid choice. Enter 1, 2, 3 or Q.")
            time.sleep(1.2)
            continue

        animate_thinking()
        cpu = random.choice(CHOICES)

        result_key = (player, cpu)
        if player == cpu:
            result = "draw"
            draws += 1
        elif OUTCOMES.get(result_key) == "win":
            result = "win"
            wins += 1
        else:
            result = "lose"
            losses += 1

        history.append((player, cpu, result))

        clear()
        print_banner()
        print_score(wins, losses, draws)
        print()
        side_by_side(player, cpu)
        print_result(result, player, cpu)
        print()
        input("  Press Enter for next round...")

if __name__ == "__main__":
    main()
