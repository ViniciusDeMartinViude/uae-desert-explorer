# Student Challenges — UAE Desert Explorer

Five beginner activities, ordered from easiest to most creative. Each challenge requires only a small change to `uae_desert_explorer.py`.

---

## Challenge 1 — Change the Points (Easiest)

**Objective:** Change how many points a correct answer earns and observe the effect on the maximum score.

**Where to edit:**
Look for this comment near the top of the file:
```
# CLASS DEMO 1: Change the starting score
STARTING_SCORE = 0
```
Also look inside any challenge function for lines like:
```python
return 20, True, -1
```
The first number (`20`) is the points awarded.

**What to change:**
Try changing `20` to `30` in `challenge_route()`. Run the game and give the best answer. Did your score go higher?

**Hint:** The maximum score is set by `MAX_SCORE = 100`. If you change points, think about whether `MAX_SCORE` should also change.

**Expected result:** The score after Round 1 will be 30 instead of 20 if you chose the best answer.

---

## Challenge 2 — Change a Message or Location

**Objective:** Personalise the game by changing a location name or the text of a message.

**Where to edit:**
Find `challenge_location()`. Look for this text inside the panel:
```python
"[bold]B[/bold] — Al Ain\n"
```
Also look for the UAE fact at the bottom of the panel:
```python
console.print("[dim]Fact: Al Ain's oasis is a UNESCO World Heritage Site.[/dim]\n")
```

**What to change:**
- Replace `"Al Ain"` with another UAE city (e.g. `"Sharjah"`) in the answer list.
- Update the clues and fact to match the new city.
- Make sure the correct answer letter still points to the right choice.

**Hint:** Keep the structure the same — only change the text inside the quote marks `"..."`.

**Expected result:** The mystery location challenge will now ask about a different city.

---

## Challenge 3 — Add a New Score Rank

**Objective:** Add a new rank for players who score exactly 100%.

**Where to edit:**
Find the `get_rank()` function:
```python
def get_rank(percentage: float) -> tuple:
    if percentage >= 90:
        return "🏆 UAE Innovation Champion", "Outstanding! ..."
    elif percentage >= 70:
        ...
```

**What to change:**
Add a new `if` block at the very top — before the existing `if percentage >= 90` line:
```python
if percentage == 100:
    return "🌟 UAE Desert Legend", "Perfect score! You are a true UAE expert!"
```

**Hint:** This new block must come BEFORE the `if percentage >= 90` block, or it will never be reached.

**Expected result:** A player with 100/100 now sees the new "UAE Desert Legend" rank.

---

## Challenge 4 — Add a New Noura AI Rule

**Objective:** Make Noura AI give different advice in a new situation.

**Where to edit:**
Find the `noura_ai_advice()` function. Look for the comment:
```python
# Rule 7: Default motivational message  (CLASS DEMO 4: add a new elif above this)
else:
    advice = "🌴 Every decision matters in the desert. Think carefully!"
```

**What to change:**
Add a new `elif` block directly above the `else` line:
```python
elif score == 0 and round_num >= 2:
    advice = "📚 No points yet — but every explorer starts somewhere. Keep going!"
```

**Hint:** An `elif` block only runs if all the `if` and previous `elif` conditions were False. Write your condition carefully.

**Expected result:** If a player has zero points after Round 2, Noura AI gives a special encouraging message.

---

## Challenge 5 — Create a New Game Challenge (Most Creative)

**Objective:** Add a sixth round with a new UAE location and a question you design.

**Where to edit:**
1. Copy the structure of `challenge_solar()` (the simplest challenge function).
2. Rename it `challenge_rak()` (for Ras Al Khaimah, for example).
3. Change the title, description, answers, and points.
4. Add a new UAE fact.

**What to add in `main()`:**
After Round 5 and before `show_final_score()`, add:
```python
# Round 6
console.print()
pts, last_correct = challenge_rak(teaching_mode)
score += pts
if last_correct:
    successful += 1
noura_ai_advice(score, water, 6, last_correct, successful, teaching_mode)
```

Also update:
```python
total_rounds = 6
MAX_SCORE    = 120   # 6 rounds × 20 points
```

**Hint for a question idea:**
> Ras Al Khaimah is known for Jebel Jais, the UAE's highest mountain. It has a zip line that is one of the longest in the world. You could ask: "What is the name of the UAE's highest mountain?"

**Expected result:** The game now has six rounds. Students who complete Challenge 5 have written their first Python function!

---

## Quick Reference

| Challenge | Concept practised | Difficulty |
|---|---|---|
| 1 | Variables and numbers | ⭐ |
| 2 | Strings and text | ⭐ |
| 3 | if/elif conditions | ⭐⭐ |
| 4 | elif inside a function | ⭐⭐ |
| 5 | Writing a new function | ⭐⭐⭐ |
