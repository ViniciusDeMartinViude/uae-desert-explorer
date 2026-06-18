# Teacher Guide — UAE Desert Explorer

A practical 20-minute demonstration plan for ages 11–16 with no prior programming experience.

---

## Before the Class

1. Create the Conda environment on your classroom machine:
   ```bash
   conda env create -f environment.yml
   conda activate uae-desert-game
   ```
2. Open `uae_desert_explorer.py` in your code editor (VS Code recommended — students can see line numbers and colours).
3. Increase the font size so the back row can read the screen.
4. Run the game once yourself so you are familiar with all five rounds.

---

## Minute-by-Minute Plan

---

### Minutes 0–3 — Run the Game

**What to do:**
- Start with the terminal. Type:
  ```bash
  python uae_desert_explorer.py
  ```
- Choose **Teaching Mode: y**
- Enter a fun name (e.g. the class name, or a student volunteer's name).
- Play through all five rounds, reading the yellow Teaching boxes aloud.
- Show the final score table.

**Questions to ask students:**
- "What do you think the program is doing when I type my name?"
- "Why does the program need to know my name?"
- "What happens if I type a wrong answer — does the program crash?"

**Expected observations:**
- Students notice the coloured boxes.
- Students see that the program reacts differently to different answers.
- Students see the score change after each round.

---

### Minutes 3–6 — Variables

**What to show (line numbers are approximate):**

Open `uae_desert_explorer.py`. Scroll to the top of `main()`.

Show these lines:
```python
score      = STARTING_SCORE
water      = WATER_START
player_name = player_name.strip()
```

Scroll to the top of the file and show:
```python
STARTING_SCORE = 0
WATER_START    = 5
```

**Live modification — CLASS DEMO 1:**
Change `STARTING_SCORE = 0` to `STARTING_SCORE = 50`. Run again.

**Questions to ask:**
- "What happened to the final score?"
- "If the starting score is 50, what is the highest score the player can reach?"
- "Can you think of another variable in real life — something that stores a number that changes?"

**Explanation for students:**
> "A variable is like a labelled box. The program writes a number or word into the box, then can read it or change it later. Here, `score` starts at zero and grows every time you make a good decision."

---

### Minutes 6–10 — Conditions

**What to show:**

Scroll to `challenge_route()`:
```python
if answer == "C":
    return 20, True, -1
elif answer == "B":
    return 10, True, 0
else:
    return 0, False, 0
```

**Live modification — CLASS DEMO 2:**
Change the `else` branch to return `5` instead of `0`. Run again.

**Questions to ask:**
- "How does the program know which points to give?"
- "What does `elif` mean? When does it run?"
- "What would happen if we removed the `else` line?"

**Explanation for students:**
> "An `if` condition asks a yes/no question. If the answer is yes, one set of instructions runs. If not, `elif` asks another question. `else` handles everything that did not match."

Also show `get_rank()` which chains four conditions to decide the player's rank title. This is a direct, visual example of if/elif/else doing a real job.

---

### Minutes 10–13 — Loops

**What to show:**

Scroll to the name-entry section in `main()`:
```python
player_name = ""
while not player_name.strip():
    player_name = Prompt.ask("Enter your explorer name")
    if not player_name.strip():
        console.print("Please enter a name to continue.")
```

Explain: "The loop keeps asking until the player types something. It cannot move forward with an empty name."

Then show the five round blocks (Rounds 1–5 in `main()`):
```python
# Round 1
pts, last_correct, water_change = challenge_route(teaching_mode)
score += pts
...
# Round 2
pts, last_correct, water_change = challenge_water(water, teaching_mode)
score += pts
```

**Live modification — CLASS DEMO 3:**
Ask: "If we wanted only 3 rounds, which two round blocks could we remove?" Let students identify them. Remove Round 4 and Round 5, run the game, and observe the lower maximum score.

**Questions to ask:**
- "Why use a loop instead of writing the question five times?"
- "What would happen if the loop never stopped — can you think of an example?"

---

### Minutes 13–17 — Noura AI

**What to show:**

Scroll to `noura_ai_advice()`. Read through the rules together as a class:

```python
if water <= 1:
    advice = "⚠️  Water is critically low! ..."
elif round_num >= 3 and successful == 0:
    advice = "💪 Don't give up! ..."
elif successful >= round_num and round_num > 1:
    advice = "🌟 Excellent! ..."
```

**Explain AI for ages 11–16:**
> "Real AI — including the kind in your phone and in smart assistants — is built on a similar idea. The program observes information, follows rules or patterns it has learned, and selects a response. The difference between this game and a large language model is the number of rules and how those rules were created. Here, a person wrote every rule by hand. A modern AI learns its rules from millions of examples — but both start from the same idea."

**Live modification — CLASS DEMO 4:**
Add a new rule together:
```python
elif score == MAX_SCORE:
    advice = "🎉 Perfect score! You are a UAE Desert Legend!"
```

Show that it must go *before* the final `else`. Run the game and trigger it.

**Questions to ask:**
- "Could Noura AI use the internet to answer? Why not?"
- "What other information could Noura AI look at?"
- "Can you think of a rule you would add?"

---

### Minutes 17–20 — Student Modifications and Score Comparison

**What to do:**
- Give each student (or pair) one task from `STUDENT_CHALLENGES.md` — Challenge 1 is the easiest.
- The simplest: change `STARTING_SCORE` or one points value.
- Students run the modified game and share their score on a whiteboard or screen.

**Score comparison activity:**
After each student plays:
- Write `Name | Score | Rank` on the board.
- Ask: "Who is the UAE Innovation Champion? Who is closest to that rank?"

**Questions to ask:**
- "If you changed a points value, did the maximum score change too?"
- "What surprised you most about how the program works?"
- "Where else in daily life do you think rule-based decisions are used?"

---

## Simple AI Explanation for Ages 11–16

You can use this explanation verbatim:

> "Noura AI is not magic and it is not alive. It is a set of instructions — just like a recipe. When you bake a cake and the recipe says 'if the batter is too thick, add more milk', that is a condition. Noura AI has conditions too. It reads the score and the water level, checks a list of if/elif rules, and picks a matching message. This is called a *rule-based system*. Modern AI like ChatGPT follows the same idea but uses millions of rules that it learned automatically from huge amounts of text. The idea — observe, decide, respond — is exactly the same."

---

## Optional Extensions for a Longer Class

| Activity | Duration | Skill level |
|---|---|---|
| Students write a new challenge function | 10 min | Beginner+ |
| Add a new location (e.g. Sharjah or Hatta) | 15 min | Beginner+ |
| Add a leaderboard that stores all scores | 15 min | Intermediate |
| Replace one Noura AI rule with a student-designed rule | 5 min | Beginner |
| Change the rank thresholds and discuss fairness | 5 min | Beginner |
| Discuss: "What would Noura AI need to be a 'real' AI?" | 10 min | Discussion |
| Add a sixth round with a new UAE location and question | 20 min | Intermediate |

---

## Key Code Sections Reference

| Topic | Location in file |
|---|---|
| Starting values to change | Top of file: `STARTING_SCORE`, `WATER_START` |
| Player name + while loop | `main()` — name entry section |
| if/elif/else example | `challenge_route()`, `get_rank()` |
| Score update (`+=`) | After each round in `main()` |
| Noura AI rules | `noura_ai_advice()` |
| Final table (Rich) | `show_final_score()` |
| Teaching tips | `show_teaching()` |
