# UAE Desert Explorer: AI Rescue Mission

A beginner-friendly Python console game designed for a 20-minute programming class for students aged 11–16 with no previous coding experience.

---

## Project Description

The player is a young explorer travelling across the UAE. A sandstorm has disrupted a network of smart environmental monitoring stations. The player must visit five UAE locations — Abu Dhabi, Dubai, Al Ain, Liwa Desert, and Fujairah — solve challenges at each site, and earn points. An offline AI assistant called **Noura AI** provides contextual advice throughout the mission.

The game is a teaching tool. It introduces variables, conditions, loops, functions, lists, and a simple rule-based AI — all within a culturally positive, UAE-themed story.

---

## Educational Objectives

| Concept | Where it appears |
|---|---|
| Variables | `score`, `water`, `player_name` |
| User input | Name entry, answer choices |
| Conditions (if / elif / else) | Every challenge, ranking, Noura AI |
| Loops (while / for) | Name validation, round sequence |
| Lists | Answer choices stored as lists |
| Functions | One function per challenge, plus helpers |
| Score calculation | `score += pts` after each round |
| Input validation | `while not player_name.strip()` |
| Offline AI / rule-based system | `noura_ai_advice()` function |

---

## Game Instructions

1. Run the game (see commands below).
2. Choose whether to activate **Teaching Mode** (recommended for class).
3. Enter your explorer name.
4. Read the mission briefing.
5. Complete five rounds, one at each UAE location.
6. Read Noura AI's advice after each round.
7. See your final score, rank, and a message to share with the class.

### Score Guide

| Points per round | Situation |
|---|---|
| +20 | Best answer |
| +10 | Acceptable answer |
| +5  | Partially correct (bonus) |
| 0   | Incorrect answer |

### Ranks

| Percentage | Rank |
|---|---|
| 90–100 % | 🏆 UAE Innovation Champion |
| 70–89 %  | 🌟 Smart Desert Explorer |
| 50–69 %  | 🧭 Rising Navigator |
| Below 50 % | 🌱 Explorer in Training |

All messages are encouraging. There is no failure state.

---

## Installation with Conda

### Step 1 — Create the environment

```bash
conda env create -f environment.yml
```

### Step 2 — Activate the environment

```bash
conda activate uae-desert-game
```

### Step 3 — Run the game

```bash
python uae_desert_explorer.py
```

### Remove and recreate (if needed)

```bash
conda env remove -n uae-desert-game
conda env create -f environment.yml
conda activate uae-desert-game
```

---

## Alternative Installation with pip

If Conda is not available:

```bash
pip install -r requirements.txt
python uae_desert_explorer.py
```

---

## Key Programming Concepts Explained

### Variables

A variable is a named storage box. The program creates several:

```python
score      = 0        # starts at zero, increases with correct answers
water      = 5        # decreases when water is used
player_name = "Layla"  # stores the player's name as text
```

### Conditions

An `if/elif/else` block lets the program make a decision:

```python
if answer == "B":
    score += 20       # best answer
elif answer == "C":
    score += 10       # acceptable answer
else:
    score += 0        # incorrect
```

### Loops

A `while` loop repeats until a condition is False:

```python
while not player_name.strip():
    player_name = input("Enter your name: ")
```

### Functions

A function is a named block of reusable code:

```python
def challenge_route(teaching_mode):
    # ... challenge code here ...
    return points, correct, water_change
```

### Lists

A list stores multiple items in one variable:

```python
valid_answers = ["A", "B", "C", "D"]
```

---

## Offline AI Component — How Noura AI Works

Noura AI is defined in the `noura_ai_advice()` function. It is **not** a large language model and does **not** use the internet.

It is a **rule-based decision system**:

1. It reads current game data: `score`, `water`, `round_num`, `last_correct`, `successful`.
2. It evaluates a series of `if/elif` conditions.
3. It selects and displays the first matching pre-written message.

**Core AI idea:** *"Observe information → Apply rules → Select a response."*

This is the same basic principle used in early expert systems, recommendation engines, and many real-world automated tools.

**Future extension (no internet needed):** The `noura_ai_advice()` function could be replaced with a locally installed machine-learning classifier (e.g. scikit-learn) or a locally running language model. The rest of the game would not change.

---

## Suggested 20-Minute Lesson Plan

| Time | Activity |
|---|---|
| 0–3 min | Run the complete game with Teaching Mode ON |
| 3–6 min | Open the file and show `score`, `water`, `player_name` |
| 6–10 min | Show the `if/elif/else` block in `challenge_route()` |
| 10–13 min | Show the `while` loop in the name-entry section |
| 13–17 min | Show `noura_ai_advice()` and add one new `elif` rule |
| 17–20 min | Students modify one value and run the game again |

---

## Student Modification Challenges

See `STUDENT_CHALLENGES.md` for five step-by-step activities.

---

## Troubleshooting

| Problem | Solution |
|---|---|
| `ModuleNotFoundError: rich` | Run `conda activate uae-desert-game` first, then retry |
| Conda command not found | Install Miniconda from conda.io (no internet during game) |
| Game crashes on input | The game validates all input — report the exact message |
| Text appears without colour | Your terminal may not support colour; try Windows Terminal |
| `python` not found | Try `python3 uae_desert_explorer.py` |

---

## Requirements

- Python 3.11 or newer
- Rich library (≥ 13.0)
- No internet connection required during gameplay
- Works on Windows, macOS, and Linux
