"""
Generate three classroom PDF documents for UAE Desert Explorer.
Run with:  python create_pdfs.py
Requires:  pip install reportlab
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, HRFlowable, KeepTogether,
)
from reportlab.platypus.flowables import Flowable

# ── Colour palette ────────────────────────────────────────────────────────────
SAND      = colors.HexColor("#F5E6C8")
GOLD      = colors.HexColor("#C8952A")
TEAL      = colors.HexColor("#007A6C")
DARK_TEAL = colors.HexColor("#005549")
SOFT_BLUE = colors.HexColor("#2B6CB0")
LIGHT_BG  = colors.HexColor("#F0F7FF")
RED_SOFT  = colors.HexColor("#9B2335")
WHITE     = colors.white
BLACK     = colors.black
LIGHT_GREY= colors.HexColor("#F7F7F7")
MID_GREY  = colors.HexColor("#CCCCCC")

PAGE_W, PAGE_H = A4

# ── Shared style builder ───────────────────────────────────────────────────────

def make_styles():
    base = getSampleStyleSheet()

    styles = {
        "title": ParagraphStyle(
            "DocTitle", fontName="Helvetica-Bold", fontSize=26,
            textColor=WHITE, alignment=TA_CENTER, spaceAfter=4,
            leading=32,
        ),
        "subtitle": ParagraphStyle(
            "DocSubtitle", fontName="Helvetica", fontSize=13,
            textColor=WHITE, alignment=TA_CENTER, spaceAfter=6,
        ),
        "h1": ParagraphStyle(
            "H1", fontName="Helvetica-Bold", fontSize=15,
            textColor=DARK_TEAL, spaceBefore=14, spaceAfter=6,
            borderPad=4,
        ),
        "h2": ParagraphStyle(
            "H2", fontName="Helvetica-Bold", fontSize=12,
            textColor=SOFT_BLUE, spaceBefore=10, spaceAfter=4,
        ),
        "body": ParagraphStyle(
            "Body", fontName="Helvetica", fontSize=10,
            textColor=BLACK, leading=15, spaceAfter=5,
            alignment=TA_JUSTIFY,
        ),
        "body_left": ParagraphStyle(
            "BodyLeft", fontName="Helvetica", fontSize=10,
            textColor=BLACK, leading=15, spaceAfter=4,
        ),
        "bullet": ParagraphStyle(
            "Bullet", fontName="Helvetica", fontSize=10,
            textColor=BLACK, leading=14, spaceAfter=3,
            leftIndent=16, bulletIndent=4,
        ),
        "code": ParagraphStyle(
            "Code", fontName="Courier", fontSize=9,
            textColor=colors.HexColor("#1A1A2E"),
            backColor=colors.HexColor("#EEF2FF"),
            leading=13, spaceAfter=4,
            leftIndent=10, rightIndent=10,
            borderPad=6,
        ),
        "caption": ParagraphStyle(
            "Caption", fontName="Helvetica-Oblique", fontSize=8,
            textColor=colors.grey, alignment=TA_CENTER, spaceAfter=4,
        ),
        "small": ParagraphStyle(
            "Small", fontName="Helvetica", fontSize=8,
            textColor=colors.grey, spaceAfter=2,
        ),
        "tip_title": ParagraphStyle(
            "TipTitle", fontName="Helvetica-Bold", fontSize=10,
            textColor=DARK_TEAL, spaceAfter=2,
        ),
        "tip_body": ParagraphStyle(
            "TipBody", fontName="Helvetica", fontSize=9,
            textColor=BLACK, leading=13, spaceAfter=0,
        ),
        "rank": ParagraphStyle(
            "Rank", fontName="Helvetica-Bold", fontSize=10,
            textColor=DARK_TEAL, leading=14, spaceAfter=2,
        ),
        "tab_header": ParagraphStyle(
            "TabHeader", fontName="Helvetica-Bold", fontSize=9,
            textColor=WHITE, alignment=TA_CENTER,
        ),
        "tab_cell": ParagraphStyle(
            "TabCell", fontName="Helvetica", fontSize=9,
            textColor=BLACK, leading=12,
        ),
        "tab_cell_bold": ParagraphStyle(
            "TabCellBold", fontName="Helvetica-Bold", fontSize=9,
            textColor=BLACK, leading=12,
        ),
    }
    return styles


# ── Header banner flowable ─────────────────────────────────────────────────────

class HeaderBanner(Flowable):
    """Coloured rectangle banner drawn at the top of the first page."""
    def __init__(self, bg, title, subtitle, width, height=3.6*cm):
        super().__init__()
        self.bg = bg
        self.title = title
        self.subtitle = subtitle
        self._width = width
        self._height = height

    def draw(self):
        c = self.canv
        # Background
        c.setFillColor(self.bg)
        c.roundRect(0, 0, self._width, self._height, 8, fill=1, stroke=0)
        # Title
        c.setFillColor(WHITE)
        c.setFont("Helvetica-Bold", 22)
        c.drawCentredString(self._width / 2, self._height - 1.4*cm, self.title)
        # Subtitle
        c.setFont("Helvetica", 11)
        c.drawCentredString(self._width / 2, self._height - 2.2*cm, self.subtitle)
        # Bottom label strip
        c.setFillColor(colors.HexColor("#00000033"))
        c.rect(0, 0, self._width, 0.6*cm, fill=1, stroke=0)

    def wrap(self, *args):
        return self._width, self._height


class SectionBox(Flowable):
    """Coloured left-border accent box for sections."""
    def __init__(self, width, height, bg=LIGHT_BG, border=TEAL):
        super().__init__()
        self._width = width
        self._height = height
        self.bg = bg
        self.border = border

    def draw(self):
        c = self.canv
        c.setFillColor(self.bg)
        c.roundRect(0, 0, self._width, self._height, 4, fill=1, stroke=0)
        c.setFillColor(self.border)
        c.rect(0, 0, 4, self._height, fill=1, stroke=0)

    def wrap(self, *args):
        return self._width, self._height


def tip_box(styles, title, *lines):
    """Return a KeepTogether block styled as a tip/info box."""
    content = [Spacer(1, 0.15*cm)]
    row_data = [[
        Paragraph(f"<b>{title}</b>", styles["tip_title"]),
    ]]
    for line in lines:
        row_data.append([Paragraph(line, styles["tip_body"])])

    tbl = Table(row_data, colWidths=["100%"])
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LIGHT_BG),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (0, 0), 8),
        ("BOTTOMPADDING", (0, -1), (-1, -1), 8),
        ("TOPPADDING", (0, 1), (-1, -1), 2),
        ("LINEAFTER", (0, 0), (0, -1), 3, TEAL),
        ("LINEBEFORE", (0, 0), (0, -1), 3, TEAL),
        ("BOX", (0, 0), (-1, -1), 0.5, MID_GREY),
        ("ROUNDEDCORNERS", [4, 4, 4, 4]),
    ]))
    return KeepTogether([content[0], tbl, Spacer(1, 0.2*cm)])


def hr(color=TEAL, thickness=0.8):
    return HRFlowable(width="100%", thickness=thickness, color=color, spaceAfter=6)


def simple_table(styles, headers, rows, col_widths, header_bg=TEAL):
    header_row = [Paragraph(h, styles["tab_header"]) for h in headers]
    table_data = [header_row]
    for row in rows:
        table_data.append([
            Paragraph(str(cell), styles["tab_cell"]) for cell in row
        ])
    tbl = Table(table_data, colWidths=col_widths)
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), header_bg),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [WHITE, LIGHT_GREY]),
        ("GRID", (0, 0), (-1, -1), 0.4, MID_GREY),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("ROUNDEDCORNERS", [4, 4, 4, 4]),
    ]))
    return tbl


# ─────────────────────────────────────────────────────────────────────────────
# PDF A — STUDENT GAME GUIDE
# ─────────────────────────────────────────────────────────────────────────────

def build_game_guide(path, styles):
    doc = SimpleDocTemplate(
        path, pagesize=A4,
        leftMargin=2*cm, rightMargin=2*cm,
        topMargin=1.8*cm, bottomMargin=2*cm,
    )
    usable = PAGE_W - 4*cm
    story = []

    # Header
    story.append(HeaderBanner(
        TEAL,
        "UAE Desert Explorer",
        "AI Rescue Mission — Student Game Guide",
        usable,
    ))
    story.append(Spacer(1, 0.4*cm))

    # Introduction
    story.append(Paragraph("Welcome, Explorer!", styles["h1"]))
    story.append(Paragraph(
        "A powerful sandstorm has knocked out five smart environmental monitoring "
        "stations across the UAE. You are a young explorer chosen for the rescue "
        "mission. Travel to five locations, make smart decisions, earn points, and "
        "help <b>Noura AI</b> — your offline AI assistant — restore the network.",
        styles["body"],
    ))
    story.append(Spacer(1, 0.2*cm))

    # Mission at a glance
    story.append(Paragraph("Your Mission at a Glance", styles["h1"]))
    glance_rows = [
        ["Step", "What Happens"],
        ["1", "Enter your explorer name."],
        ["2", "Choose whether to turn on Teaching Mode (recommended!)."],
        ["3", "Read the mission briefing."],
        ["4", "Complete 5 rounds — one per UAE location."],
        ["5", "Listen to Noura AI after each round."],
        ["6", "See your final score, rank, and message."],
        ["7", "Compare your score with the rest of the class."],
    ]
    story.append(simple_table(styles,
        ["Step", "What Happens"],
        glance_rows[1:],
        [1.5*cm, usable - 1.5*cm],
    ))
    story.append(Spacer(1, 0.3*cm))

    # The five locations
    story.append(Paragraph("The Five Locations", styles["h1"]))
    loc_rows = [
        ["Round", "Location", "Challenge Type", "UAE Fact"],
        ["1", "Abu Dhabi", "Choose the safest route through a sandstorm.",
         "Capital and largest emirate of the UAE."],
        ["2", "Dubai", "Manage water to restart the cooling system.",
         "Home to the world's tallest building, the Burj Khalifa."],
        ["3", "Mystery City", "Identify a UAE location from four clues.",
         "The answer is a UNESCO World Heritage Site."],
        ["4", "Liwa Desert", "Decide how to help a rare wild animal.",
         "The Arabian Oryx was brought back from near-extinction here."],
        ["5", "Fujairah", "Solve a maths puzzle about solar panels.",
         "The UAE is home to one of the world's largest solar plants."],
    ]
    story.append(simple_table(styles,
        ["Round", "Location", "Challenge", "UAE Fact"],
        loc_rows[1:],
        [1.4*cm, 2.4*cm, 5.5*cm, usable - 9.3*cm],
    ))
    story.append(Spacer(1, 0.3*cm))

    # Scoring
    story.append(Paragraph("Scoring", styles["h1"]))
    story.append(Paragraph(
        "Each round can earn up to <b>20 points</b>. "
        "The maximum total score is <b>100 points</b>.",
        styles["body"],
    ))
    story.append(Spacer(1, 0.15*cm))
    score_rows = [
        ["Points", "What it means"],
        ["+20", "Best possible answer — excellent thinking!"],
        ["+10", "Good answer — solid decision."],
        ["+5",  "Partial credit — close, but not the best choice."],
        ["+0",  "Incorrect — read the explanation and learn for next time."],
    ]
    story.append(simple_table(styles,
        ["Points", "What it means"],
        score_rows[1:],
        [2*cm, usable - 2*cm],
    ))
    story.append(Spacer(1, 0.3*cm))

    # Ranks
    story.append(Paragraph("Explorer Ranks", styles["h1"]))
    rank_rows = [
        ["Percentage", "Rank", "Message"],
        ["90 – 100 %", "Trophy  UAE Innovation Champion",
         "Outstanding! You mastered every challenge."],
        ["70 – 89 %",  "Star  Smart Desert Explorer",
         "Well done! You made excellent decisions."],
        ["50 – 69 %",  "Compass  Rising Navigator",
         "Good effort! You are growing as an explorer."],
        ["Below 50 %", "Seedling  Explorer in Training",
         "Keep exploring — every journey teaches something new!"],
    ]
    story.append(simple_table(styles,
        ["Percentage", "Rank", "Message"],
        rank_rows[1:],
        [2.5*cm, 5*cm, usable - 7.5*cm],
    ))
    story.append(Spacer(1, 0.3*cm))

    # Teaching mode
    story.append(Paragraph("Teaching Mode", styles["h1"]))
    story.append(Paragraph(
        "At the start of the game you are asked: <i>Would you like to activate "
        "Teaching Mode? [y/n]</i>",
        styles["body"],
    ))
    story.append(Paragraph(
        "Type <b>y</b> and press Enter to switch it on. "
        "Yellow panels will appear throughout the game explaining programming "
        "ideas such as variables, conditions, and loops — in plain language. "
        "These tips do not affect your score.",
        styles["body"],
    ))
    story.append(Spacer(1, 0.2*cm))
    story.append(tip_box(styles, "Tip — Teaching Mode is great for class",
        "Your teacher may ask you to turn Teaching Mode on so you can discuss "
        "the yellow panels together. It is a safe choice — say yes!",
    ))

    # Noura AI
    story.append(Paragraph("Noura AI — Your Offline Assistant", styles["h1"]))
    story.append(Paragraph(
        "After each round, <b>Noura AI</b> gives you advice. "
        "Noura AI is <b>not</b> connected to the internet and is not ChatGPT or "
        "any online service. It is a small program that reads your score, water "
        "level, and round number, then picks the most helpful message using a list "
        "of rules — just like a recipe.",
        styles["body"],
    ))
    story.append(Paragraph(
        "This is the core idea behind all AI: <i>observe information, apply rules, "
        "select a response.</i>",
        styles["body"],
    ))
    story.append(Spacer(1, 0.2*cm))
    story.append(tip_box(styles, "What Noura AI looks at",
        "Your current score",
        "How much water you have left",
        "Which round you are in",
        "Whether your last answer was correct",
        "How many challenges you have solved successfully",
    ))

    # Water resource
    story.append(Paragraph("Managing Your Water", styles["h1"]))
    story.append(Paragraph(
        "You start with <b>5 water units</b>. Some rounds use water; others do not. "
        "If your water reaches zero, Noura AI will warn you. "
        "Water does not directly affect your score, but good water management "
        "shows you are thinking about resources — just like a real desert explorer.",
        styles["body"],
    ))

    # Tips for success
    story.append(Paragraph("Tips for Success", styles["h1"]))
    tips = [
        "Read every question carefully before answering.",
        "Look for clues in the question text — they are always there.",
        "Think about the environment: the UAE cares deeply about sustainability.",
        "Use maths when you see numbers — write it on paper if needed.",
        "There are no trick questions. The best answer is always the safest, "
        "most responsible, or most logical one.",
        "A low score is not failure — it is a starting point. "
        "Play again and improve!",
    ]
    for tip in tips:
        story.append(Paragraph(f"• {tip}", styles["bullet"]))
    story.append(Spacer(1, 0.2*cm))

    # Quick reference card
    story.append(PageBreak())
    story.append(Paragraph("Quick Reference Card", styles["h1"]))
    story.append(Paragraph(
        "Cut out or photograph this table to keep beside you while playing.",
        styles["caption"],
    ))
    story.append(Spacer(1, 0.2*cm))
    card_rows = [
        ["Round", "Location", "Key idea", "Max pts"],
        ["1", "Abu Dhabi", "Safest route in a sandstorm?", "20"],
        ["2", "Dubai", "How much water to use?", "20"],
        ["3", "Mystery City", "Which city matches all clues?", "20"],
        ["4", "Liwa Desert", "Best action for wildlife?", "20"],
        ["5", "Fujairah", "20 units / 4 per panel = ?", "20"],
        ["Total", "", "", "100"],
    ]
    story.append(simple_table(styles,
        ["Round", "Location", "Key Idea", "Max Points"],
        card_rows[1:],
        [1.5*cm, 3*cm, usable - 6.5*cm, 2*cm],
    ))
    story.append(Spacer(1, 0.4*cm))

    # UAE facts callout
    story.append(Paragraph("UAE Facts Used in the Game", styles["h1"]))
    facts = [
        ("Abu Dhabi", "Capital and largest emirate; hosts major sustainability initiatives."),
        ("Dubai", "Burj Khalifa — world's tallest building (828 m)."),
        ("Al Ain", "Known as the 'Garden City'; UNESCO World Heritage oasis."),
        ("Liwa Desert", "Home to the Arabian Oryx, reintroduced after near-extinction."),
        ("Fujairah", "Near Jebel Jais, the UAE's highest peak."),
        ("Solar energy", "Noor Abu Dhabi — one of the world's largest single solar plants."),
    ]
    fact_rows = [[Paragraph(f"<b>{loc}</b>", styles["tab_cell_bold"]),
                  Paragraph(fact, styles["tab_cell"])] for loc, fact in facts]
    fact_tbl = Table(fact_rows, colWidths=[3*cm, usable - 3*cm])
    fact_tbl.setStyle(TableStyle([
        ("ROWBACKGROUNDS", (0, 0), (-1, -1), [WHITE, SAND]),
        ("GRID", (0, 0), (-1, -1), 0.4, MID_GREY),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
    ]))
    story.append(fact_tbl)
    story.append(Spacer(1, 0.4*cm))

    story.append(Paragraph(
        "Good luck, Explorer! The UAE monitoring network is counting on you.",
        ParagraphStyle("Closing", fontName="Helvetica-Bold", fontSize=11,
                       textColor=DARK_TEAL, alignment=TA_CENTER, spaceAfter=4),
    ))
    story.append(hr())

    doc.build(story, onFirstPage=_add_footer, onLaterPages=_add_footer)
    print(f"  Created: {path}")


# ─────────────────────────────────────────────────────────────────────────────
# PDF B — TEACHER PRESENTATION GUIDE
# ─────────────────────────────────────────────────────────────────────────────

def build_teacher_guide(path, styles):
    doc = SimpleDocTemplate(
        path, pagesize=A4,
        leftMargin=2*cm, rightMargin=2*cm,
        topMargin=1.8*cm, bottomMargin=2*cm,
    )
    usable = PAGE_W - 4*cm
    story = []

    story.append(HeaderBanner(
        DARK_TEAL,
        "UAE Desert Explorer — Teacher Guide",
        "20-Minute Classroom Demonstration Plan",
        usable,
    ))
    story.append(Spacer(1, 0.4*cm))

    # Overview
    story.append(Paragraph("Overview", styles["h1"]))
    story.append(Paragraph(
        "This guide supports a 20-minute live programming demonstration for students "
        "aged 11–16 with no prior coding experience. The game is played and modified "
        "on screen while students watch and participate. The goal is to show that "
        "programs are simply <i>instructions that humans write</i>, and that even a "
        "simple game uses the same ideas found in professional software.",
        styles["body"],
    ))
    story.append(Spacer(1, 0.2*cm))
    story.append(tip_box(styles, "Before the class",
        "1.  Run: conda env create -f environment.yml",
        "2.  Run: conda activate uae-desert-game",
        "3.  Open uae_desert_explorer.py in VS Code (font size 16+).",
        "4.  Run the game once yourself so you know every round.",
        "5.  Display both the terminal and the code editor side by side.",
    ))
    story.append(Spacer(1, 0.3*cm))

    # Minute plan
    story.append(Paragraph("Minute-by-Minute Demonstration Plan", styles["h1"]))

    segments = [
        ("0 – 3 min", TEAL, "Run the Complete Game",
         [
             "Start the terminal. Type: python uae_desert_explorer.py",
             "Select Teaching Mode: y",
             "Use a student volunteer's name or a fun class name.",
             "Play all 5 rounds, reading yellow teaching panels aloud.",
             "Show the final score table.",
         ],
         [
             "Ask: 'What do you think happens when I type my name?'",
             "Ask: 'Why does the program need to know my name?'",
             "Observe: students notice the game reacts to different answers.",
         ]),
        ("3 – 6 min", SOFT_BLUE, "Explain Variables",
         [
             "Open uae_desert_explorer.py in the editor.",
             "Scroll to the top of the file. Show: STARTING_SCORE = 0",
             "Scroll to main(). Show: score = STARTING_SCORE, water = WATER_START",
             "LIVE EDIT — CLASS DEMO 1: Change STARTING_SCORE = 0 to STARTING_SCORE = 50",
             "Save and run. Ask students: 'What changed? Can the score now reach 150?'",
         ],
         [
             "Ask: 'What is a variable?' (Answer: a named box that stores a value.)",
             "Ask: 'What variables do you have in real life?' (age, height, score...)",
             "Expected: students see the final score jump by 50.",
         ]),
        ("6 – 10 min", GOLD, "Explain Conditions",
         [
             "Scroll to challenge_route(). Read the if/elif/else block aloud.",
             "Show get_rank() — four conditions that decide the player's title.",
             "LIVE EDIT — CLASS DEMO 2: Change the else branch from 0 to 5 points.",
             "Run and choose the worst answer in Round 1. Show the 5 appears.",
         ],
         [
             "Ask: 'What does elif mean?' (else if — another question if the first was No.)",
             "Ask: 'What happens if we remove the else line entirely?'",
             "Ask: 'Where else do you think conditions are used?' (traffic lights, apps...)",
         ]),
        ("10 – 13 min", RED_SOFT, "Explain Loops",
         [
             "Scroll to the while loop in main() (name entry section).",
             "Explain: 'This loop keeps asking until the player types something.'",
             "Show the five round blocks below it.",
             "LIVE EDIT — CLASS DEMO 3: Comment out Round 5. Run. Score max is now 80.",
         ],
         [
             "Ask: 'Why use a loop instead of writing the same code five times?'",
             "Ask: 'What would happen if the loop never stopped?'",
             "Expected: students see the game end after Round 4 with a lower maximum.",
         ]),
        ("13 – 17 min", DARK_TEAL, "Explain the Offline AI",
         [
             "Scroll to noura_ai_advice(). Read the rules aloud together.",
             "Say: 'This is NOT ChatGPT. It has no internet. It is a list of if rules.'",
             "LIVE EDIT — CLASS DEMO 4: Add a new elif above the final else:",
             "    elif score == MAX_SCORE:",
             "        advice = 'Perfect score! You are a UAE Desert Legend!'",
             "Run and achieve a perfect score to trigger the new rule.",
         ],
         [
             "Ask: 'How does real AI differ from this?' (Scale of rules; learned, not hand-written.)",
             "Ask: 'Could Noura AI give a wrong answer?' (Yes — rules have limits.)",
             "Say: 'The idea is the same in every AI: observe, apply rules, respond.'",
         ]),
        ("17 – 20 min", colors.HexColor("#6B46C1"), "Student Modifications and Score Comparison",
         [
             "Give each student (or pair) Challenge 1 from STUDENT_CHALLENGES.md.",
             "They change one value and run the game.",
             "Write Name | Score | Rank on the whiteboard as results come in.",
             "Optional: ask one student to show their change on the projector.",
         ],
         [
             "Ask: 'If you doubled the points, did the maximum score double too?'",
             "Ask: 'What surprised you most about how the program works?'",
             "Ask: 'Where do you think rule-based decisions are used in daily life?'",
         ]),
    ]

    for time_label, accent, title, actions, questions in segments:
        story.append(KeepTogether([
            Spacer(1, 0.2*cm),
            # Time + title row
            Table(
                [[
                    Paragraph(time_label, ParagraphStyle(
                        "TL", fontName="Helvetica-Bold", fontSize=10,
                        textColor=WHITE, alignment=TA_CENTER)),
                    Paragraph(title, ParagraphStyle(
                        "TT", fontName="Helvetica-Bold", fontSize=11,
                        textColor=WHITE)),
                ]],
                colWidths=[2.2*cm, usable - 2.2*cm],
                style=TableStyle([
                    ("BACKGROUND", (0, 0), (0, 0), accent),
                    ("BACKGROUND", (1, 0), (1, 0), accent),
                    ("TOPPADDING", (0, 0), (-1, -1), 5),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
                    ("LEFTPADDING", (0, 0), (-1, -1), 8),
                    ("ROUNDEDCORNERS", [4, 4, 0, 0]),
                ]),
            ),
            # Content box
            Table(
                [[
                    # Actions column
                    Table(
                        [[Paragraph("<b>Actions</b>", styles["tip_title"])]] +
                        [[Paragraph(f"• {a}", styles["tip_body"])] for a in actions],
                        colWidths=["100%"],
                        style=TableStyle([
                            ("TOPPADDING", (0, 0), (-1, -1), 3),
                            ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
                            ("LEFTPADDING", (0, 0), (-1, -1), 6),
                        ]),
                    ),
                    # Questions column
                    Table(
                        [[Paragraph("<b>Ask / Expect</b>", styles["tip_title"])]] +
                        [[Paragraph(f"• {q}", styles["tip_body"])] for q in questions],
                        colWidths=["100%"],
                        style=TableStyle([
                            ("TOPPADDING", (0, 0), (-1, -1), 3),
                            ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
                            ("LEFTPADDING", (0, 0), (-1, -1), 6),
                        ]),
                    ),
                ]],
                colWidths=[usable * 0.55, usable * 0.45],
                style=TableStyle([
                    ("BACKGROUND", (0, 0), (-1, -1), LIGHT_BG),
                    ("BOX", (0, 0), (-1, -1), 0.5, MID_GREY),
                    ("LINEBEFORE", (1, 0), (1, -1), 0.5, MID_GREY),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("TOPPADDING", (0, 0), (-1, -1), 6),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
                    ("ROUNDEDCORNERS", [0, 0, 4, 4]),
                ]),
            ),
            Spacer(1, 0.1*cm),
        ]))

    story.append(PageBreak())

    # Key code sections
    story.append(Paragraph("Key Code Sections Reference", styles["h1"]))
    ref_rows = [
        ["Topic", "Location in file", "What to show"],
        ["Starting values", "Top: STARTING_SCORE, WATER_START",
         "These two constants control the whole game's difficulty."],
        ["Player name + while loop", "main() — name entry section",
         "Show the loop keeps repeating until input is valid."],
        ["if / elif / else", "challenge_route(), get_rank()",
         "Best visual example of branching logic."],
        ["Score update (+=)", "After each round in main()",
         "score += pts — simple but central to the whole game."],
        ["Noura AI rules", "noura_ai_advice()",
         "7 elif blocks, each checking a different game state."],
        ["Final table (Rich)", "show_final_score()",
         "Show how Rich builds a formatted table in 10 lines."],
    ]
    story.append(simple_table(styles,
        ["Topic", "Location", "What to show"],
        ref_rows[1:],
        [3*cm, 4.5*cm, usable - 7.5*cm],
    ))
    story.append(Spacer(1, 0.4*cm))

    # AI explanation
    story.append(Paragraph("Explaining AI to Ages 11–16", styles["h1"]))
    story.append(Paragraph(
        "You can read this explanation verbatim or adapt it:",
        styles["body"],
    ))
    story.append(Spacer(1, 0.15*cm))
    story.append(tip_box(styles, "Script — What is AI?",
        '"Noura AI is not magic and is not alive. It is a set of instructions — '
        'like a recipe. When a recipe says if the batter is too thick, add more '
        'milk — that is a condition. Noura AI has conditions too. It reads the '
        'score and water level, checks a list of if/elif rules, and picks the best '
        'matching message. Modern AI like ChatGPT follows the same idea but uses '
        'millions of rules that it learned automatically from huge amounts of text. '
        'The core idea — observe, decide, respond — is exactly the same."',
    ))
    story.append(Spacer(1, 0.3*cm))

    # Optional extensions
    story.append(Paragraph("Optional Extensions for a Longer Class", styles["h1"]))
    ext_rows = [
        ["Activity", "Time", "Level"],
        ["Write a new challenge function together", "10 min", "Beginner+"],
        ["Add a new UAE location (e.g. Sharjah)", "15 min", "Beginner+"],
        ["Replace one Noura AI rule with a student rule", "5 min", "Beginner"],
        ["Add a sixth round and update MAX_SCORE", "20 min", "Intermediate"],
        ["Discuss: What would Noura AI need to be 'real' AI?", "10 min", "Discussion"],
        ["Compare: rule-based vs machine-learning", "10 min", "Discussion"],
    ]
    story.append(simple_table(styles,
        ["Activity", "Est. Time", "Level"],
        ext_rows[1:],
        [usable - 4.5*cm, 2*cm, 2.5*cm],
    ))
    story.append(Spacer(1, 0.4*cm))

    # Commands cheatsheet
    story.append(Paragraph("Commands Cheat Sheet", styles["h1"]))
    cmds = [
        ("Create environment", "conda env create -f environment.yml"),
        ("Activate environment", "conda activate uae-desert-game"),
        ("Run the game", "python uae_desert_explorer.py"),
        ("Remove environment", "conda env remove -n uae-desert-game"),
    ]
    for label, cmd in cmds:
        story.append(Paragraph(f"<b>{label}:</b>", styles["body_left"]))
        story.append(Paragraph(cmd, styles["code"]))
    story.append(Spacer(1, 0.2*cm))
    story.append(hr())

    doc.build(story, onFirstPage=_add_footer, onLaterPages=_add_footer)
    print(f"  Created: {path}")


# ─────────────────────────────────────────────────────────────────────────────
# PDF C — STUDENT CHALLENGES
# ─────────────────────────────────────────────────────────────────────────────

def build_student_challenges(path, styles):
    doc = SimpleDocTemplate(
        path, pagesize=A4,
        leftMargin=2*cm, rightMargin=2*cm,
        topMargin=1.8*cm, bottomMargin=2*cm,
    )
    usable = PAGE_W - 4*cm
    story = []

    story.append(HeaderBanner(
        SOFT_BLUE,
        "UAE Desert Explorer — Student Challenges",
        "Five coding activities from easiest to most creative",
        usable,
    ))
    story.append(Spacer(1, 0.4*cm))

    story.append(Paragraph(
        "Each challenge asks you to make a small change to the file "
        "<b>uae_desert_explorer.py</b>. After every change, save the file and "
        "run the game again to see what happened. You do not need to understand "
        "the whole program — just find the right section and make one small edit.",
        styles["body"],
    ))
    story.append(Spacer(1, 0.15*cm))
    story.append(tip_box(styles, "How to save and run",
        "1. Edit the file in your code editor.",
        "2. Press Ctrl + S (Windows) or Cmd + S (Mac) to save.",
        "3. In the terminal, type:  python uae_desert_explorer.py",
        "4. Press Enter and play to see the effect of your change.",
    ))
    story.append(Spacer(1, 0.3*cm))

    challenges = [
        {
            "num": "1",
            "stars": "Easy",
            "star_color": TEAL,
            "title": "Change the Points Awarded",
            "objective": (
                "Change how many points the best answer earns in one round "
                "and observe the effect on the final score."
            ),
            "where": (
                "Open uae_desert_explorer.py. Find the function challenge_route() "
                "(search for 'def challenge_route'). Look for this line near the end:"
            ),
            "code": "return 20, True, -1    # (points, correct, water_change)",
            "instruction": (
                "Change the number 20 to 30. Save and run the game. "
                "Choose option C in Round 1 (the best answer). "
                "Did you earn 30 points instead of 20?"
            ),
            "hint": (
                "The first number in the return line is always the points awarded. "
                "You can also try changing it in other challenge functions."
            ),
            "expect": (
                "The score after Round 1 will show 30 instead of 20. "
                "If you also update MAX_SCORE = 110 at the top of the file, "
                "the percentage and rank will stay accurate."
            ),
        },
        {
            "num": "2",
            "stars": "Easy",
            "star_color": TEAL,
            "title": "Change a Message or UAE Location",
            "objective": (
                "Personalise the game by changing the text of a message or "
                "replacing a UAE location with a different one."
            ),
            "where": (
                "Find the function challenge_location() (search for "
                "'def challenge_location'). Inside the panel text, find:"
            ),
            "code": '"[bold]B[/bold] — Al Ain\\n"',
            "instruction": (
                "Change 'Al Ain' to another UAE city of your choice, for example "
                "'Ras Al Khaimah'. Update the clues and UAE fact to match. "
                "Keep the correct answer letter pointing to the right city."
            ),
            "hint": (
                "Only change the text inside the quote marks '\"...\"'. "
                "The structure of the code stays exactly the same."
            ),
            "expect": (
                "The Mystery Location round will now ask about a different city. "
                "Make sure at least one clue matches your new city!"
            ),
        },
        {
            "num": "3",
            "stars": "Medium",
            "star_color": GOLD,
            "title": "Add a New Score Rank",
            "objective": (
                "Add a special rank for players who achieve a perfect score of 100%."
            ),
            "where": (
                "Find the function get_rank() (search for 'def get_rank'). "
                "It starts with:"
            ),
            "code": (
                "def get_rank(percentage: float) -> tuple:\n"
                "    if percentage >= 90:\n"
                "        return 'UAE Innovation Champion', '...'"
            ),
            "instruction": (
                "Add a new if block at the very top — BEFORE the existing "
                "if percentage >= 90 line:\n\n"
                "    if percentage == 100:\n"
                "        return 'UAE Desert Legend', 'Perfect! You solved every challenge!'"
            ),
            "hint": (
                "The new block must come BEFORE the if percentage >= 90 block. "
                "If it comes after, Python will never reach it (because 100 >= 90 is True)."
            ),
            "expect": (
                "Play the game and choose the best answer every time. "
                "Your final rank should now show 'UAE Desert Legend' instead of "
                "'UAE Innovation Champion'."
            ),
        },
        {
            "num": "4",
            "stars": "Medium",
            "star_color": GOLD,
            "title": "Add a New Noura AI Rule",
            "objective": (
                "Teach Noura AI to give a special message in a new situation."
            ),
            "where": (
                "Find the function noura_ai_advice(). "
                "Look for this comment near the bottom:"
            ),
            "code": (
                "# Rule 7: Default motivational message\n"
                "else:\n"
                "    advice = \"Every decision matters in the desert.\""
            ),
            "instruction": (
                "Add a new elif block ABOVE the else line:\n\n"
                "    elif score == 0 and round_num >= 2:\n"
                "        advice = 'No points yet — every explorer starts somewhere!'"
            ),
            "hint": (
                "An elif only runs if all the conditions above it were False. "
                "Place it just before the final else. "
                "Use == for 'is equal to' and >= for 'is greater than or equal to'."
            ),
            "expect": (
                "Start the game and choose the wrong answer in both Round 1 and "
                "Round 2. After Round 2, Noura AI should give the new message."
            ),
        },
        {
            "num": "5",
            "stars": "Creative",
            "star_color": RED_SOFT,
            "title": "Create a New Game Challenge",
            "objective": (
                "Add a sixth round with a new UAE location and a question you design."
            ),
            "where": (
                "Find challenge_solar() at the bottom of the challenge functions. "
                "Copy its structure and create a new function."
            ),
            "code": (
                "def challenge_rak(teaching_mode: bool) -> tuple:\n"
                "    # Your new challenge here\n"
                "    ..."
            ),
            "instruction": (
                "Step 1: Copy challenge_solar() and rename it challenge_rak().\n"
                "Step 2: Change the title, description, answers, and fact to be about "
                "Ras Al Khaimah (or any UAE location you like).\n"
                "Step 3: In main(), after the Round 5 block, add a Round 6 block "
                "that calls your new function.\n"
                "Step 4: Update total_rounds = 6 and MAX_SCORE = 120."
            ),
            "hint": (
                "Idea for a question: Jebel Jais in Ras Al Khaimah is "
                "1,934 metres tall. How many full kilometres is that? "
                "Answer: 1 km (since 1934 m < 2000 m). "
                "You decide the answers and points!"
            ),
            "expect": (
                "The game now has six rounds. Your new round appears after Fujairah. "
                "Students who complete this challenge have written their first "
                "Python function from scratch."
            ),
        },
    ]

    for ch in challenges:
        # Section header
        header_bg = ch["star_color"]
        star_label = {"Easy": "EASY", "Medium": "MEDIUM", "Creative": "CREATIVE"}[ch["stars"]]
        story.append(KeepTogether([
            Spacer(1, 0.3*cm),
            Table([[
                Paragraph(
                    f"<b>Challenge {ch['num']} — {star_label}</b>",
                    ParagraphStyle("CHL", fontName="Helvetica-Bold", fontSize=11,
                                   textColor=WHITE)),
                Paragraph(
                    f"<b>{ch['title']}</b>",
                    ParagraphStyle("CHT", fontName="Helvetica-Bold", fontSize=12,
                                   textColor=WHITE)),
            ]],
            colWidths=[3.5*cm, usable - 3.5*cm],
            style=TableStyle([
                ("BACKGROUND", (0, 0), (-1, -1), header_bg),
                ("TOPPADDING", (0, 0), (-1, -1), 7),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
                ("LEFTPADDING", (0, 0), (-1, -1), 10),
                ("ROUNDEDCORNERS", [4, 4, 0, 0]),
            ])),
        ]))

        # Content
        def ch_row(label, text):
            return Table([[
                Paragraph(f"<b>{label}</b>", styles["tip_title"]),
                Paragraph(text, styles["tip_body"]),
            ]], colWidths=[2.5*cm, usable - 2.5*cm],
            style=TableStyle([
                ("BACKGROUND", (0, 0), (-1, -1), LIGHT_BG),
                ("TOPPADDING", (0, 0), (-1, -1), 4),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LINEBEFORE", (1, 0), (1, -1), 0.5, MID_GREY),
            ]))

        story.append(ch_row("Objective", ch["objective"]))
        story.append(ch_row("Where to edit", ch["where"]))

        # Code block
        story.append(Table([[
            Paragraph(ch["code"].replace("\n", "<br/>"), styles["code"]),
        ]], colWidths=[usable],
        style=TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#EEF2FF")),
            ("BOX", (0, 0), (-1, -1), 0.5, colors.HexColor("#B0B0D0")),
            ("TOPPADDING", (0, 0), (-1, -1), 6),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ])))

        instr_text = ch["instruction"].replace("\n", "<br/>")
        story.append(ch_row("What to change", instr_text))
        story.append(ch_row("Hint", ch["hint"]))
        story.append(ch_row("Expected result", ch["expect"]))

        # Close box border bottom
        story.append(Table([[""]], colWidths=[usable],
        style=TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), LIGHT_BG),
            ("BOX", (0, 0), (-1, -1), 0.5, MID_GREY),
            ("ROUNDEDCORNERS", [0, 0, 4, 4]),
            ("TOPPADDING", (0, 0), (-1, -1), 3),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ])))
        story.append(Spacer(1, 0.2*cm))

    # Summary table
    story.append(PageBreak())
    story.append(Paragraph("Quick Summary", styles["h1"]))
    sum_rows = [
        ["#", "Title", "Concept", "Difficulty"],
        ["1", "Change the points", "Variables / numbers", "Easy"],
        ["2", "Change a message", "Strings / text", "Easy"],
        ["3", "Add a new rank", "if / elif conditions", "Medium"],
        ["4", "Add an AI rule", "elif inside a function", "Medium"],
        ["5", "Create a new round", "Writing a function", "Creative"],
    ]
    story.append(simple_table(styles,
        ["#", "Title", "Concept Practised", "Difficulty"],
        sum_rows[1:],
        [1.2*cm, 5.0*cm, 6.5*cm, 4.3*cm],
    ))
    story.append(Spacer(1, 0.4*cm))
    story.append(tip_box(styles, "Remember",
        "You cannot break the game permanently. If something goes wrong, "
        "ask your teacher or just undo your last change (Ctrl + Z).",
        "Save the file before running — changes only take effect after saving.",
        "Read error messages carefully — they usually tell you exactly what went wrong.",
    ))
    story.append(hr())

    doc.build(story, onFirstPage=_add_footer, onLaterPages=_add_footer)
    print(f"  Created: {path}")


# ─────────────────────────────────────────────────────────────────────────────
# PAGE FOOTER
# ─────────────────────────────────────────────────────────────────────────────

def _add_footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 7)
    canvas.setFillColor(colors.grey)
    canvas.drawString(
        2*cm, 1.2*cm,
        "UAE Desert Explorer: AI Rescue Mission  |  Python Programming Class",
    )
    canvas.drawRightString(
        PAGE_W - 2*cm, 1.2*cm,
        f"Page {doc.page}",
    )
    canvas.restoreState()


# ─────────────────────────────────────────────────────────────────────────────
# ENTRY POINT
# ─────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    styles = make_styles()

    print("Generating PDF files...")

    build_game_guide(
        "student_game_guide.pdf",
        styles,
    )
    build_teacher_guide(
        "teacher_presentation_guide.pdf",
        styles,
    )
    build_student_challenges(
        "student_challenges.pdf",
        styles,
    )

    print("\nDone! Three PDF files created:")
    print("  student_game_guide.pdf")
    print("  teacher_presentation_guide.pdf")
    print("  student_challenges.pdf")
