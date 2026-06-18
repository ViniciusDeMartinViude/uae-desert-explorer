"""
UAE Desert Explorer: AI Rescue Mission
A beginner-friendly Python game for ages 11-16.

Educational goals: variables, input, conditions, loops, lists,
functions, score calculation, input validation, and offline AI.

Noura AI is a RULE-BASED system — not a large language model.
It reads game variables and applies conditions to select advice.
Core AI idea: "Observe data -> Apply rules -> Select a response."
"""

import time
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, Confirm
from rich.rule import Rule

console = Console()

# ─────────────────────────────────────────────────────────────────────────────
# GAME SETTINGS  (CLASS DEMO 1: Change starting score or water here)
# ─────────────────────────────────────────────────────────────────────────────

STARTING_SCORE = 0       # CLASS DEMO 1: Try changing this to 10 and run again
WATER_START    = 5       # Starting water units for the player
MAX_SCORE      = 100     # 5 rounds × 20 points each


# ─────────────────────────────────────────────────────────────────────────────
# TEACHING MODE HELPER
# ─────────────────────────────────────────────────────────────────────────────

def show_teaching(title: str, message: str, teaching_mode: bool) -> None:
    """Display a teaching tip inside a yellow panel when teaching mode is on."""
    if not teaching_mode:
        return
    console.print(Panel(
        f"[bold yellow]{message}[/bold yellow]",
        title=f"[bright_blue]💡 {title}[/bright_blue]",
        border_style="yellow",
        padding=(0, 1),
    ))


# ─────────────────────────────────────────────────────────────────────────────
# NOURA AI — OFFLINE RULE-BASED ASSISTANT
# ─────────────────────────────────────────────────────────────────────────────
# This is NOT ChatGPT, Claude, or any online service.
# Noura AI is a small decision system that works completely offline.
# It reads game variables (score, water, round, performance) and uses
# if/elif/else conditions to choose an appropriate pre-written message.
#
# Future extension idea: replace this function with a local ML model
# (e.g. scikit-learn) or a locally installed LLM — still no internet needed.
# ─────────────────────────────────────────────────────────────────────────────

def noura_ai_advice(score: int, water: int, round_num: int,
                    last_correct: bool, successful: int,
                    teaching_mode: bool) -> None:
    """
    Noura AI selects advice by examining current game data.
    CLASS DEMO 4: Add a new rule (elif block) inside this function.
    """
    show_teaching(
        "AI Idea",
        "Noura AI just read score, water, and round number, then picked a "
        "message using if/elif rules — no internet, no magic.",
        teaching_mode,
    )

    # Rule 1: Water is critically low
    if water <= 1:
        advice = "⚠️  Water is critically low! Choose options that conserve resources."
    # Rule 2: Player is struggling in later rounds
    elif round_num >= 3 and successful == 0:
        advice = "💪 Don't give up! Read each question carefully — every point counts."
    # Rule 3: Player answered correctly and is doing very well
    elif successful >= round_num and round_num > 1:
        advice = "🌟 Excellent! Your decisions are restoring the monitoring network!"
    # Rule 4: Last answer was correct — quick encouragement
    elif last_correct:
        advice = "✅ Good choice! Keep making smart, informed decisions."
    # Rule 5: Mid-game reminder
    elif round_num == 3:
        advice = "🔬 Halfway there! Balance your resources and knowledge carefully."
    # Rule 6: Strong score — advanced encouragement
    elif score >= 60:
        advice = "🏆 Strong score! You clearly understand UAE sustainability."
    # Rule 7: Default motivational message  (CLASS DEMO 4: add a new elif above this)
    else:
        advice = "🌴 Every decision matters in the desert. Think carefully!"

    console.print(Panel(
        f"[bold cyan]Noura AI:[/bold cyan] [white]{advice}[/white]",
        title="[bold green]🤖 Noura AI Assistant[/bold green]",
        border_style="cyan",
        padding=(0, 1),
    ))


# ─────────────────────────────────────────────────────────────────────────────
# CHALLENGE FUNCTIONS — one per round
# ─────────────────────────────────────────────────────────────────────────────

def challenge_route(teaching_mode: bool) -> tuple:
    """Round 1 — Abu Dhabi: Choose the safest route through a sandstorm."""
    console.print(Rule("[bold yellow]Round 1 — Abu Dhabi: Safe Route[/bold yellow]"))
    console.print(Panel(
        "[white]A sandstorm is approaching! You must reach the Abu Dhabi monitoring\n"
        "station to restart it. Three routes are available — choose wisely.[/white]\n\n"
        "[bold]A[/bold] — Cross the open desert directly  (fastest, but exposed)\n"
        "[bold]B[/bold] — Follow the coastal highway      (longer, but sheltered)\n"
        "[bold]C[/bold] — Wait at a rest stop until the storm passes",
        title="[bold yellow]🏙️  Abu Dhabi — Route Selection[/bold yellow]",
        border_style="yellow",
    ))
    console.print("[dim]Fact: Abu Dhabi is the capital of the UAE and the largest emirate.[/dim]\n")

    show_teaching(
        "Programming Idea",
        "An if/elif/else condition lets the program react differently to each answer.",
        teaching_mode,
    )

    answer = Prompt.ask("Your choice", choices=["A", "B", "C", "a", "b", "c"]).upper()

    # CLASS DEMO 2: Change what happens for each answer below
    if answer == "C":
        console.print("[green]Smart! Waiting is the safest option. You use 1 water unit. +20 points[/green]")
        return 20, True, -1        # (points, correct, water_change)
    elif answer == "B":
        console.print("[yellow]Good thinking! The highway is much safer. +10 points[/yellow]")
        return 10, True, 0
    else:
        console.print("[red]The open desert in a sandstorm is very dangerous. +0 points[/red]")
        return 0, False, 0


def challenge_water(water: int, teaching_mode: bool) -> tuple:
    """Round 2 — Dubai: Manage your water supply to restart the station."""
    console.print(Rule("[bold blue]Round 2 — Dubai: Water Management[/bold blue]"))
    console.print(Panel(
        f"[white]You reach the Dubai station. You have [bold]{water}[/bold] water units.\n"
        "The station needs cooling water to restart. How much will you use?[/white]\n\n"
        f"[bold]A[/bold] — Use all {water} units  (station restarts fully, no water left)\n"
        "[bold]B[/bold] — Use 2 units           (partial restart, water saved for later)\n"
        "[bold]C[/bold] — Use 0 units           (find a wind-powered alternative)",
        title="[bold blue]🏙️  Dubai — Resource Management[/bold blue]",
        border_style="blue",
    ))
    console.print("[dim]Fact: Dubai is home to the Burj Khalifa, the world's tallest building.[/dim]\n")

    show_teaching(
        "Programming Idea",
        f"The variable 'water' currently stores the value {water}. "
        "Variables change as the game continues.",
        teaching_mode,
    )

    answer = Prompt.ask("Your choice", choices=["A", "B", "C", "a", "b", "c"]).upper()

    if answer == "B":
        console.print("[green]Perfect balance! Station restarted and water saved. +20 points[/green]")
        return 20, True, -2
    elif answer == "C":
        console.print("[yellow]Creative! Wind power works — no water used. +10 points[/yellow]")
        return 10, True, 0
    else:
        console.print("[yellow]Station is running, but you used all your water. +10 points[/yellow]")
        return 10, False, -water


def challenge_location(teaching_mode: bool) -> tuple:
    """Round 3 — Mystery Location: Identify the UAE location from clues."""
    console.print(Rule("[bold green]Round 3 — Mystery Location[/bold green]"))
    console.print(Panel(
        "[white]The AI network has scrambled the location data!\n"
        "Read the clues and identify the correct UAE location.[/white]\n\n"
        "[bold yellow]Clues:[/bold yellow]\n"
        "  • Famous for ancient falconry traditions\n"
        "  • Sits near the Hajar Mountains\n"
        "  • Has the UAE's largest natural oasis\n"
        "  • Often called the 'Garden City'\n\n"
        "[bold]A[/bold] — Sharjah\n"
        "[bold]B[/bold] — Al Ain\n"
        "[bold]C[/bold] — Ras Al Khaimah\n"
        "[bold]D[/bold] — Hatta",
        title="[bold green]🗺️  Mystery Location Challenge[/bold green]",
        border_style="green",
    ))
    console.print("[dim]Fact: Al Ain's oasis is a UNESCO World Heritage Site.[/dim]\n")

    show_teaching(
        "Programming Idea",
        "A list can store multiple items. Here the choices [A, B, C, D] "
        "are a list of possible answers.",
        teaching_mode,
    )

    answer = Prompt.ask("Your choice", choices=["A", "B", "C", "D", "a", "b", "c", "d"]).upper()

    if answer == "B":
        console.print("[green]Correct! Al Ain is the Garden City with the largest oasis. +20 points[/green]")
        return 20, True
    elif answer == "D":
        console.print("[yellow]Hatta is also near the Hajar Mountains, but Al Ain fits all clues. +5 points[/yellow]")
        return 5, False
    else:
        console.print("[red]Not quite — Al Ain was the answer. It matches every clue! +0 points[/red]")
        return 0, False


def challenge_environment(teaching_mode: bool) -> tuple:
    """Round 4 — Liwa Desert: Make an environmentally responsible decision."""
    console.print(Rule("[bold magenta]Round 4 — Liwa Desert: Wildlife Decision[/bold magenta]"))
    console.print(Panel(
        "[white]Near the Liwa monitoring station you spot a rare Arabian Oryx.\n"
        "The animal looks tired. What do you do?[/white]\n\n"
        "[bold]A[/bold] — Move very close to take a photo\n"
        "[bold]B[/bold] — Keep your distance and report it to rangers\n"
        "[bold]C[/bold] — Leave some of your food and walk away\n"
        "[bold]D[/bold] — Try to guide it towards a nearby water point",
        title="[bold magenta]🌵 Liwa Desert — Environmental Decision[/bold magenta]",
        border_style="magenta",
    ))
    console.print("[dim]Fact: The Arabian Oryx was reintroduced to the UAE after near-extinction.[/dim]\n")

    show_teaching(
        "Programming Idea",
        "elif means 'else if' — another condition checked only when the first was False.",
        teaching_mode,
    )

    answer = Prompt.ask("Your choice", choices=["A", "B", "C", "D", "a", "b", "c", "d"]).upper()

    if answer == "B":
        console.print("[green]Excellent! Keeping distance protects wildlife. Rangers can help properly. +20 points[/green]")
        return 20, True
    elif answer == "D":
        console.print("[yellow]Good instinct, but trained rangers know the best way to help. +10 points[/yellow]")
        return 10, True
    elif answer == "C":
        console.print("[yellow]Kind thought, but human food can harm wild animals. +5 points[/yellow]")
        return 5, False
    else:
        console.print("[red]Getting too close stresses wildlife. Always keep a safe distance. +0 points[/red]")
        return 0, False


def challenge_solar(teaching_mode: bool) -> tuple:
    """Round 5 — Fujairah: Solve a simple solar-energy maths puzzle."""
    console.print(Rule("[bold red]Round 5 — Fujairah: Solar Energy Puzzle[/bold red]"))
    console.print(Panel(
        "[white]The Fujairah station runs entirely on solar power.\n\n"
        "Each solar panel produces [bold]4 units[/bold] of energy per hour.\n"
        "The station needs [bold]20 units[/bold] to restart.\n\n"
        "How many panels are needed?[/white]\n\n"
        "[bold]A[/bold] — 3 panels\n"
        "[bold]B[/bold] — 5 panels\n"
        "[bold]C[/bold] — 8 panels\n"
        "[bold]D[/bold] — 10 panels",
        title="[bold red]☀️  Fujairah — Solar Energy Puzzle[/bold red]",
        border_style="red",
    ))
    console.print("[dim]Fact: Noor Abu Dhabi is one of the world's largest single solar plants.[/dim]\n")

    show_teaching(
        "Programming Idea",
        "Computers solve maths the same way you do: 20 ÷ 4 = 5 panels.",
        teaching_mode,
    )

    answer = Prompt.ask("Your choice", choices=["A", "B", "C", "D", "a", "b", "c", "d"]).upper()

    if answer == "B":
        console.print("[green]Correct! 20 ÷ 4 = 5 panels. Great calculation! +20 points[/green]")
        return 20, True
    elif answer == "C":
        console.print("[yellow]8 panels give 32 units — more than needed. The answer is 5. +5 points[/yellow]")
        return 5, False
    else:
        console.print("[red]5 panels × 4 units = 20 units exactly. Try the maths next time! +0 points[/red]")
        return 0, False


# ─────────────────────────────────────────────────────────────────────────────
# SCORING AND RANKING
# ─────────────────────────────────────────────────────────────────────────────

def get_rank(percentage: float) -> tuple:
    """Return a rank title and an encouraging message based on percentage."""
    # CLASS DEMO 2: Add a new elif rank here (e.g. 95%+ = "Desert Legend")
    if percentage >= 90:
        return "🏆 UAE Innovation Champion", "Outstanding! You mastered every challenge."
    elif percentage >= 70:
        return "🌟 Smart Desert Explorer", "Well done! You made excellent decisions."
    elif percentage >= 50:
        return "🧭 Rising Navigator", "Good effort! You are growing as an explorer."
    else:
        return "🌱 Explorer in Training", "Keep exploring — every journey teaches something new!"


def show_final_score(player_name: str, score: int,
                     successful: int, total_rounds: int) -> None:
    """Build and display the final score table using Rich."""
    percentage = (score / MAX_SCORE) * 100
    rank_title, rank_message = get_rank(percentage)

    table = Table(
        title="[bold yellow]🌟 Mission Complete — Final Results[/bold yellow]",
        border_style="yellow",
        show_lines=True,
    )
    table.add_column("Category",   style="bold cyan",  width=28)
    table.add_column("Result",     style="white",      width=28)

    table.add_row("Explorer",               player_name)
    table.add_row("Final Score",            f"{score} / {MAX_SCORE}")
    table.add_row("Percentage",             f"{percentage:.0f}%")
    table.add_row("Successful Decisions",   f"{successful} / {total_rounds}")
    table.add_row("Rank",                   rank_title)

    console.print()
    console.print(table)
    console.print(Panel(
        f"[bold white]{rank_message}[/bold white]",
        title=rank_title,
        border_style="gold1",
        padding=(0, 1),
    ))


# ─────────────────────────────────────────────────────────────────────────────
# MAIN GAME FUNCTION
# ─────────────────────────────────────────────────────────────────────────────

def main() -> None:
    console.clear()

    # Welcome banner
    console.print(Panel(
        "[bold yellow]UAE Desert Explorer[/bold yellow]\n"
        "[cyan]AI Rescue Mission[/cyan]\n\n"
        "[white]A sandstorm has disrupted smart monitoring stations across the UAE.\n"
        "Travel to five locations, solve challenges, and restore the network\n"
        "with help from [bold cyan]Noura AI[/bold cyan] — your offline AI assistant.[/white]",
        title="[bold green]🌴  Welcome!  🌴[/bold green]",
        border_style="green",
        padding=(1, 2),
    ))
    console.print()

    # Teaching mode
    teaching_mode = Confirm.ask(
        "[yellow]Would you like to activate Teaching Mode?[/yellow]",
        default=False,
    )
    console.print()

    show_teaching(
        "Programming Idea",
        "Teaching Mode is ON. Watch for yellow boxes — they explain "
        "programming ideas while you play!",
        teaching_mode,
    )

    # Player name — a while loop validates the input
    show_teaching(
        "Programming Idea",
        "A while loop repeats the name question until the player types something.",
        teaching_mode,
    )

    player_name = ""
    while not player_name.strip():                     # loop until name is valid
        player_name = Prompt.ask("[bold cyan]Enter your explorer name[/bold cyan]")
        if not player_name.strip():
            console.print("[red]Please enter a name to continue.[/red]")

    player_name = player_name.strip()

    show_teaching(
        "Programming Idea",
        f"The variable player_name now stores the value: '{player_name}'",
        teaching_mode,
    )

    console.print(f"\n[bold green]Welcome, {player_name}! Your mission begins now.[/bold green]\n")
    time.sleep(0.8)

    # Mission briefing
    console.print(Panel(
        f"[white]Explorer [bold]{player_name}[/bold], Noura AI has detected damage "
        "at 5 monitoring stations across the UAE.\n\n"
        "Your mission:\n"
        "  🏙️  Visit locations across the UAE\n"
        "  🧠  Solve challenges using knowledge and logic\n"
        "  💧  Manage your water supply carefully\n"
        "  🌿  Make environmentally responsible choices\n"
        "  🤖  Follow advice from Noura AI\n\n"
        f"Starting water: [bold cyan]{WATER_START}[/bold cyan] units  |  "
        f"Starting score: [bold cyan]{STARTING_SCORE}[/bold cyan] points",
        title="[bold cyan]📋 Mission Briefing[/bold cyan]",
        border_style="cyan",
        padding=(1, 2),
    ))
    console.print()
    Prompt.ask("[dim]Press Enter to begin your mission[/dim]", default="")
    console.print()

    # ── Game variables ────────────────────────────────────────────────────────
    score      = STARTING_SCORE   # CLASS DEMO 1: change STARTING_SCORE at the top
    water      = WATER_START
    successful = 0                # number of challenges answered correctly
    total_rounds = 5              # CLASS DEMO 3: change number of rounds (also add/remove challenges)
    last_correct = False

    show_teaching(
        "Programming Idea",
        "A for loop repeats instructions a set number of times — once per round.",
        teaching_mode,
    )

    # ── Round 1 — Abu Dhabi ───────────────────────────────────────────────────
    console.print()
    pts, last_correct, water_change = challenge_route(teaching_mode)
    score  += pts                 # CLASS DEMO 5: change how many points are added
    water   = max(0, water + water_change)
    if last_correct:
        successful += 1
    show_teaching(
        "Programming Idea",
        f"score is now {score}. The += operator added {pts} to the previous value.",
        teaching_mode,
    )
    noura_ai_advice(score, water, 1, last_correct, successful, teaching_mode)
    time.sleep(0.4)

    # ── Round 2 — Dubai ───────────────────────────────────────────────────────
    console.print()
    pts, last_correct, water_change = challenge_water(water, teaching_mode)
    score  += pts
    water   = max(0, water + water_change)
    if last_correct:
        successful += 1
    show_teaching(
        "Programming Idea",
        f"score = {score}, water = {water}. Both variables have been updated.",
        teaching_mode,
    )
    noura_ai_advice(score, water, 2, last_correct, successful, teaching_mode)
    time.sleep(0.4)

    # ── Round 3 — Mystery Location ────────────────────────────────────────────
    console.print()
    pts, last_correct = challenge_location(teaching_mode)
    score += pts
    if last_correct:
        successful += 1
    noura_ai_advice(score, water, 3, last_correct, successful, teaching_mode)
    time.sleep(0.4)

    # ── Round 4 — Liwa Desert ─────────────────────────────────────────────────
    console.print()
    pts, last_correct = challenge_environment(teaching_mode)
    score += pts
    if last_correct:
        successful += 1
    noura_ai_advice(score, water, 4, last_correct, successful, teaching_mode)
    time.sleep(0.4)

    # ── Round 5 — Fujairah ────────────────────────────────────────────────────
    console.print()
    pts, last_correct = challenge_solar(teaching_mode)
    score += pts
    if last_correct:
        successful += 1
    noura_ai_advice(score, water, 5, last_correct, successful, teaching_mode)

    # ── Final results ─────────────────────────────────────────────────────────
    console.print()
    console.print(Rule("[bold yellow]Mission Complete![/bold yellow]"))
    show_final_score(player_name, score, successful, total_rounds)

    # Classroom score sharing
    console.print()
    console.print(Panel(
        "[white]Share your score with the class!\n"
        f"[bold cyan]{player_name}[/bold cyan] scored "
        f"[bold yellow]{score} / {MAX_SCORE}[/bold yellow] "
        f"([bold]{(score / MAX_SCORE) * 100:.0f}%[/bold])[/white]",
        title="[bold green]📊 Classroom Score Comparison[/bold green]",
        border_style="green",
    ))
    console.print("\n[dim]Thank you for playing UAE Desert Explorer![/dim]\n")


# ─────────────────────────────────────────────────────────────────────────────
# ENTRY POINT
# ─────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    main()
