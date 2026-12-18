"""Hub pages (Home, Chapters, Trainers, Look Up, 3D Models, Explore, Progress) and the shared tool pages,
laid out exactly as OrgChem's: site bar, crumbs, subnav, title, lede, about, scripts, page foot."""
from pagekit import fm, site, dv, back, subnav, lede, about, pagefoot, cards, join
from registry import TRAINERS, GROUPS

SUB = {
    "Trainers": [("Trainers", "Overview"), ("Question Drill", "Question Drill"), ("Spaced Review", "Spaced Review"), ("Mock Exams", "Mock Exams"), ("Build the Proof", "Build the Proof"), ("Redo Mistakes", "Redo Mistakes"),
                 ("Daily 10", "Daily 10"), ("Question Bank", "Questions"), ("Chapter Questions", "Chapter Qs"), ("Flashcard Flip", "Flip")],
    "Exam Prep": [("Exam Prep", "Overview"), ("Practice Papers", "Practice Papers"), ("Mini Papers", "Mini Papers"), ("Revision Planner", "Planner"), ("Spec Checklist", "Spec"), ("Mistake Log", "Mistake Log")],
    "Progress": [("Progress", "Overview"), ("All-Time Stats", "All Time"), ("Progress Report", "This Week"), ("Quests and Records", "Quests"), ("Badges", "Badges"), ("Weak Spots", "Weak Spots")],
    "Look Up": [("Look Up", "Overview"), ("Formula Book", "Formula Book"), ("Statistical Tables", "Tables"), ("Spec Checklist", "Spec"), ("All Equations", "Formulae"), ("All Definitions", "Definitions")],
    "Explore": [("Explore", "Overview"), ("Chapter Mind Maps", "Mind Maps"), ("Course Map", "Course Map"), ("Study Ambience", "Ambience")],
    "Chapters": [("Chapters", "All"), ("Pure Chapters", "Pure"), ("Mechanics Chapters", "Mechanics"), ("Statistics Chapters", "Statistics"), ("All Definitions", "Definitions"), ("All Equations", "Formulae"), ("Proof Index", "Proofs")],
}
HUB_LABEL = {"Challenges": "Challenges", "Trainers": "Trainers", "Exam Prep": "Exams", "Progress": "Progress", "Look Up": "Look Up", "Explore": "Explore", "Chapters": "Chapters"}


FREE_BOOKS = """Several chapters now have extra sections written alongside these books. Each of those sections starts with a **Read alongside** line that names the exact sections to open. The notes here are written in our own words; the books are free to read online.

## Calculus
| Book | Covers | Matches chapters |
|---|---|---|
| [OpenStax *Calculus Volume 1*](https://openstax.org/details/books/calculus-volume-1) | limits, derivatives, the Mean Value Theorem, integration | 11–12, 17–19, 40 |
| [OpenStax *Calculus Volume 2*](https://openstax.org/details/books/calculus-volume-2) | integration techniques, improper integrals, differential equations, series, polar curves | 15, 18, 32–36, 39, 41, 44 |
| [OpenStax *Calculus Volume 3*](https://openstax.org/details/books/calculus-volume-3) | vectors, partial derivatives, Lagrange multipliers, multiple integrals, vector calculus | 31, 47, 48 |
| [Boelkins, *Active Calculus*](https://activecalculus.org/) | derivatives as rates, Riemann sums, numerical integration, slope fields | 11, 12, 19, 32, 36 |

## Proof
| Book | Covers | Matches chapters |
|---|---|---|
| [Hammack, *Book of Proof*](https://richardhammack.github.io/BookOfProof/) | logic, sets, direct proof, contrapositive, contradiction, induction | 1, 37 |

OpenStax books are licensed CC BY-NC-SA 4.0, *Active Calculus* is CC BY-SA 4.0 and *Book of Proof* is CC BY-ND 4.0. Nothing from them is copied here: the sections they inspired are new writing that credits them."""


def tool_page(title, hub, lede_txt, scripts, about_txt=None, extra_css=("oc-tool",), tags=("oc/study-tools",), sub=None, body_after=""):
    sub_items = SUB.get(sub or hub)
    label_for = dict(sub_items).get(title) if sub_items else None
    return join(
        fm(["oc-wide"] + list(extra_css) + ["oc-site"], list(tags)),
        site(hub),
        back([["00 Home", "⌂ Home"], [hub, HUB_LABEL.get(hub, hub)], [None, title]]),
        subnav(sub_items, label_for or "") if sub_items else "",
        f"# {title}",
        lede(lede_txt),
        about(about_txt) if about_txt else "",
        *scripts,
        body_after,
        pagefoot([(hub, f"← Back to {HUB_LABEL.get(hub, hub)}"), ("00 Home", "⌂ Home")]))


def hub_page(name, lede_txt, blocks, css=("oc-hub",)):
    sub_items = SUB.get(name)
    return join(
        fm(["oc-wide", "oc-site"] + list(css), ["oc/hub"]),
        site(name),
        back([["00 Home", "⌂ Home"], [None, name]]),
        subnav(sub_items, sub_items[0][1]) if sub_items else "",
        f"# {name}",
        lede(lede_txt),
        *blocks,
        pagefoot([("00 Home", "⌂ Home")]))


def hub_page_tab(hub, label, title, lede_txt, blocks):
    sub_items = SUB.get(hub)
    return join(
        fm(["oc-wide", "oc-site", "oc-hub"], ["oc/hub"]),
        site(hub),
        back([["00 Home", "⌂ Home"], [hub, HUB_LABEL.get(hub, hub)], [None, title]]),
        subnav(sub_items, label),
        f"# {title}",
        lede(lede_txt),
        *blocks,
        pagefoot([(hub, f"← All chapters"), ("00 Home", "⌂ Home")]))


def trainer_cards(group):
    return cards([[t[1], t[2], t[3]] for t in TRAINERS if t[4] == group])


def pages(S):
    """S: stats dict. Returns {path: markdown}."""
    out = {}
    nch = S["chapters"]
    out["00 Home.md"] = join(
        fm(["oc-dash", "oc-site", "oc-home"], ["oc/home"]),
        site(None),
        dv("decks", raw="{silent: true}"), dv("zhome"),
        "## Exam countdown and weak spots\n" + dv("countdown"),
        "## Everything in Maths\n" + cards([["Chapters", "📚", f"{nch} chapters, A-level to Year 3"], ["Trainers", "🎯", f"{len(TRAINERS)} trainers · {S['drill']:,} drill questions"], ["Challenges", "🏔️", f"{S['n_chal']:,} new questions, levels 1–5"], ["Exam Prep", "📝", f"{S['papers']} papers, {S['minis']} mini papers"],
                                ["Look Up", "🔎", "Formula book, tables, spec"], ["Explore", "🧭", "Mind maps and the course map"], ["Progress", "🏆", "Level, badges, quests"]]))
    out["Chapters.md"] = hub_page("Chapters", f"All {nch} chapters, from A-level Pure Mathematics through Statistics, Mechanics and Further Maths to the first, second and third years of a university maths degree. Open one to read its notes, work through its proofs and test yourself.", [
        dv("chapters", {"parts": S["parts"]}),
        "## Across all chapters\n" + cards([["All Definitions", "📖", f"{S['defs']:,} definitions"], ["All Equations", "🧮", f"{S['eqns']} formulae"], ["Proof Index", "✍️", f"{S['derivs']} proofs and derivations"],
                                           ["Formula Book", "📒", "Every formula you're given"]])])
    BR = {
        "Pure": ("Pure mathematics from AS to the third year: algebra, functions, calculus, proof, complex numbers, linear algebra and analysis.",
                 [["A-level Pure", 1, 19], ["Further Maths", 28, 36], ["University Year 1", 37, 44, [37, 38, 39, 40, 41, 42, 43, 44, 46]],
                  ["University Year 2", 47, 55, [47, 48, 49, 50, 51, 54, 55]], ["University Year 3", 56, 58]]),
        "Mechanics": ("Kinematics, forces, projectiles and moments, then the maths that mechanics runs on: vectors and differential equations.",
                      [["A-level Mechanics", 24, 27], ["Tools for mechanics", 0, 0, [13, 31, 36, 44, 48]]]),
        "Statistics": ("Data, probability and inference from AS to the third year: distributions, hypothesis tests, estimation, Bayesian methods and stochastic processes.",
                       [["A-level Statistics", 20, 23], ["University Year 1", 45, 45], ["University Year 2", 52, 53], ["University Year 3", 59, 62]]),
    }
    for name, (txt, parts) in BR.items():
        out[f"{name} Chapters.md"] = hub_page_tab("Chapters", name, f"{name}", txt, [dv("chapters", {"parts": parts})])
    out["Trainers.md"] = hub_page("Trainers", f"{len(TRAINERS)} trainers, at least ten for each way of revising, plus the question banks. The calculation drills hold {S['drill']:,} questions: type the answer as you'd write it and it is checked properly (fractions, surds, expressions, equations, sets, vectors, matrices).", [
        dv("zbig", {"items": [["Spaced Review", "cards", "Flashcards", f"{S['cards']:,} cards with spaced review"], ["Question Bank", "target", "Question bank", f"{S['qbank']:,} exam-style questions, auto-marked"],
                               ["Question Drill", "calc", "Calculations", f"{S['drill']:,} questions, checked properly"], ["Practice Papers", "paper", "Papers", f"{S['papers']} papers, {S['minis']} mini papers"]]}),
        "## More ways in\n" + cards([["Question Drill", "🔢", f"{S['drill']:,} questions, every chapter"], ["Spaced Review", "🔁", "Formulae, definitions and misses, spaced"], ["Mock Exams", "⏱️", "Timed, auto-marked, grade estimate"],
                              ["Build the Proof", "✍️", "Put each proof in order"], ["Redo Mistakes", "♻️", "Everything you got wrong, spaced out"]]),
        *[f"## {g}\n> [!lede]\n> {d}\n\n" + trainer_cards(g) for g, d in GROUPS]])
    out["Challenges.md"] = hub_page("Challenges", f"{S['n_chal']:,} new questions: 500 for each of {len(S['challenges'])} topics, 100 at each difficulty from 1 (warm-up) to 5 (extreme). None of them appears anywhere else on the site. Type the answer and it is marked straight away; hints come one step at a time.", [
        dv("challenge", {"hub": True}),
        about("Each topic has five levels of 100 questions. **1 Warm-up**: one idea, one or two steps. **2 Standard**: a typical exam question. **3 Hard**: the hardest A-level parts and Further Maths. **4 Challenge**: several steps, in the style of STEP and MAT questions. **5 Extreme**: university and olympiad flavour.\n\nThe difficulty scale was set by comparing with published graded question banks (A-level topic tests, STEP and MAT papers, NRICH and university problem sheets); every question here is new, generated for this site and checked by computer algebra, and its model answer is run through the same marker you use. Every answer counts towards XP, Weak Spots (under the topic's main chapter) and Redo Mistakes.")],
        css=("oc-hub", "oc-challenges"))
    for t in S["challenges"]:
        out[f"10 Challenges/{t['page']}.md"] = tool_page(t["page"], "Challenges", f"{t['n']} questions on {t['blurb'][0].lower() + t['blurb'][1:]}: 100 at each level from 1 to 5.", [dv("challenge", {"key": t["key"]})],
                                                         "Pick a level, then a square (or press **Next unsolved**). Green squares are solved, red ones are wrong last time, amber ones were solved before but missed last time. **Hint** shows the worked solution one step at a time; **Show solution** gives up on the question (it comes back in Redo Mistakes).",
                                                         extra_css=("oc-tool", "oc-challenges"), tags=("oc/challenges",))
    out["Look Up.md"] = hub_page("Look Up", "Reference pages for when you need a formula, a value or a definition quickly.", [
        cards([["Formula Book", "📒", "Given formulae + key results"], ["Statistical Tables", "📊", "Normal distribution, critical values"], ["Spec Checklist", "✅", "Course spec + notes, red/yellow/green"],
               ["All Equations", "🧮", "Every formula, searchable"], ["All Definitions", "📖", "Every definition, searchable"], ["Proof Index", "✍️", "Every proof by chapter"],
               ["Command Words", "🗝️", "What each exam word asks"], ["Free Books", "📚", "Free textbooks to read alongside"], ["Search", "🔎", "Search the whole site"]])])
    out["Explore.md"] = hub_page("Explore", "The course as a whole: how the chapters connect, and somewhere calm to work.", [
        "## Big picture\n" + cards([["Chapter Mind Maps", "🕸️", "Each chapter on one page"], ["Course Map", "🗺️", "How the 62 chapters build on each other"]]),
        "## Play with it\n" + cards([["Graph Lab", "📈", "Transformations, polar curves, phase portraits, distributions"]]),
        "## Your space\n" + cards([["Study Ambience", "🌙", "Calm full-screen focus mode"], ["Look and Feel", "🎨", "Accent colour, text size, width"]])],
        css=("oc-hub", "oc-explore"))
    out["Progress.md"] = hub_page("Progress", "Your level, quests, badges and the numbers behind them.", [
        dv("syncnote"), dv("decks", raw="{silent: true}"), dv("zprog"),
        "## Level, quests and trophies\n" + dv("game", raw='{panel: "overview"}'),
        "## Revision tools\n" + dv("revstats"), dv("xmark", raw="{summary: true}"),
        "## Challenges\n" + dv("challenge", {"hub": True}),
        cards([["All-Time Stats", "📈", "Everything, all time"], ["Quests and Records", "🗺️", "Quests and bests"], ["Badges", "🏅", "Bronze to diamond"], ["Weak Spots", "🔥", "Where marks are lost"],
               ["Progress Report", "📊", "This week vs last"], ["Focus Timer", "⏱️", "Timed sessions"], ["Challenges", "🏔️", "Your progress on all 25 topics"]])])
    out["Practise.md"] = join(fm(["oc-wide", "oc-site", "oc-hub"], ["oc/hub"]), site("Trainers"), back([["00 Home", "⌂ Home"], [None, "Practise"]]), "# Practise", lede("Moved: everything is on the Trainers page."), cards([["Trainers", "🎯", "Open Trainers"]]))

    T = "08 Study Tools/"
    keys = dv("keys")
    out[T + "Question Bank.md"] = tool_page("Question Bank", "Trainers", f"{S['qbank']:,} exam-style questions across all {nch} chapters · multiple choice, proofs and worked questions",
                                            [dv("qbank"), keys], "Filter by chapter, type and level, type your answer and press Mark my answer: answers are auto-marked against the mark scheme (the final answer is checked properly and correct working earns the method marks), and you can change the mark or mark it yourself. Your marks feed [[Weak Spots]] and the [[Progress Report]]. Questions you drop marks on come back sooner.")
    out[T + "Chapter Questions.md"] = tool_page("Chapter Questions", "Trainers", f"{S['chq']:,} practice questions from every chapter, auto-marked", [dv("chq")],
                                                "Every chapter's Practice Questions in one place: written questions and worked questions with full solutions. Pick a chapter, type an answer and it is marked against the mark scheme.")
    out[T + "Daily 10.md"] = tool_page("Daily 10", "Trainers", "Ten mixed questions a day from every trainer, weighted to your weak chapters", [dv("daily"), keys],
                                       "The same ten all day, so you can stop and come back. Wrong answers go into your [[Trainer Mistakes Deck]]. Finishing it every day builds your streak and Daily 10 badges.")
    out[T + "Mock Exams.md"] = tool_page("Mock Exams", "Trainers", "Pick chapters and a length, sit it against the clock, then it is auto-marked with a grade estimate", [dv("mock"), keys],
                                         "Built from the Question Bank. Every mark can be changed or self-marked. Leaving the page keeps your place.")
    out[T + "Redo Mistakes.md"] = tool_page("Redo Mistakes", "Trainers", "Every question you got wrong in the trainers, banks, chapter questions and papers", [dv("redo"), keys],
                                            "A mistake comes back the day after you made it. Get it right and it comes back 3 days later; get it right again and it is cleared.")
    out[T + "Spaced Review.md"] = tool_page("Spaced Review", "Trainers", "Formulae, definitions and every question you missed, on one spaced schedule", [dv("srs"), keys],
                                            "Say the answer, check it, then rate how well you knew it. Good answers come back later and weak ones sooner.")
    out[T + "Glossary Quiz.md"] = tool_page("Glossary Quiz", "Trainers", f"{S['defs']:,} definitions from all {nch} chapters · read the definition, type the term", [dv("glossary"), keys],
                                            "Spelling slips and British/US spellings still count. Close answers get half credit. Switch to *multiple choice* for a quicker round. Terms you miss come back more often.")
    out[T + "Mini Papers.md"] = tool_page("Mini Papers", "Exam Prep", f"{S['minis']} mini papers: 30 minutes, 30 marks, each from one level (A-level Pure, Stats and Mechanics, Further, Year 1, 2 or 3)", [dv("mini")],
                                          "Pick a paper and start the clock. When you finish, each answer is auto-marked against the mark scheme: tick or untick any mark point to change it, or switch to self-marking and award the marks yourself.", tags=("oc/study-tools",))
    out[T + "Revision Planner.md"] = tool_page("Revision Planner", "Exam Prep", "A day-by-day plan to your exam date", [dv("planner")])
    out[T + "Spec Checklist.md"] = tool_page("Spec Checklist", "Exam Prep", f"Two checklists: the **Course spec** ({S['spec']} learning outcomes) and the **Notes spec** (every section of the notes, with its key points)", [dv("spec")],
                                             "Rate each line *Not yet*, *Shaky* or *Got it*. Open a block to see its points, use *read* to jump to that section of the notes, and *practise* to open the Question Bank on that chapter. Your ratings are saved separately for each tab.")
    out[T + "All-Time Stats.md"] = tool_page("All-Time Stats", "Progress", "Everything you have done, all time", [dv("decks", raw="{silent: true}"), dv("game", raw="{silent: true}"), dv("zprog", {"all": True}), "## Your year, bests and chapters\n" + dv("alltime")])
    out[T + "Progress Report.md"] = tool_page("Progress Report", "Progress", "This week against last week", [dv("decks", {"silent": True}), dv("progress")])
    out[T + "Quests and Records.md"] = tool_page("Quests and Records", "Progress", "Weekly quests, personal bests and records", [dv("decks", raw="{silent: true}"), dv("game", raw='{panel: "quests"}')])
    out[T + "Badges.md"] = tool_page("Badges", "Progress", "Bronze, silver, gold, platinum and diamond, then prestige", [dv("decks", {"silent": True}), dv("badges")])
    out[T + "Weak Spots.md"] = tool_page("Weak Spots", "Progress", "Where you lose marks, from your papers, trainers, recall checks and mistake log", [dv("heatmap")],
                                         "Red is weakest, grey has no data yet. *Focus next* combines every measure, with buttons to practise that chapter or open its level drill. *Weakest question types* comes from the drills, so you can see exactly which kind of question costs you marks. Click any chapter to open its notes.")
    out[T + "Focus Timer.md"] = tool_page("Focus Timer", "Progress", "Timed focus sessions that count towards your level", [dv("focus")])
    out[T + "Study Plan.md"] = tool_page("Study Plan", "Exam Prep", "What to do next, chapter by chapter", [dv("plan")])
    out[T + "Free Books.md"] = tool_page("Free Books", "Look Up", "Free, legal textbooks that go with these notes", [FREE_BOOKS])
    out[T + "Search.md"] = tool_page("Search", "Look Up", "Search chapters, definitions, formulae, trainers and papers", [dv("search")])
    out[T + "Study Tools.md"] = tool_page("Study Tools", "Trainers", "Every tool on one page", [cards([[t[1], t[2], t[3]] for t in TRAINERS])])
    E = "06 Exam Prep/"
    out[E + "Exam Prep.md"] = join(
        fm(["oc-wide", "oc-site"], ["oc/exam-prep"]), site("Exam Prep"), back([["00 Home", "⌂ Home"], [None, "Exam Prep"]]), subnav(SUB["Exam Prep"], "Overview"),
        "# Exam Prep", lede(f"{S['papers'] - nch} full practice papers (A-level, Further Maths and university years 1–3), a paper for every chapter, and {S['minis']} mini papers, all with mark schemes"),
        about("Type your answers straight into any paper: each part is auto-marked against the mark scheme, you can change any mark, and the total fills itself in. Press Save to log it here (or tick the next Redo box and type your score by hand). Then log what you dropped in the [[Mistake Log]]: it rebuilds the [[Missed Topics Deck]] automatically."),
        cards([["Practice Papers", "📄", f"{S['papers']} papers + mark schemes"], ["Mini Papers", "⏱️", f"{S['minis']} papers, 30 min, 30 marks"], ["Mock Exams", "🕐", "Pick chapters + length, grade estimate"],
               ["Revision Planner", "🗓️", "Daily plan to a goal date"], ["Spec Checklist", "✅", "Course spec + notes"], ["Formula Book", "📒", "Use it in every paper"]]),
        dv("decks", raw="{silent: true}"), dv("xmark", raw="{summary: true}"), dv("exam-prep", {"papers": "all"}),
        "## Decks\n- [[Missed Topics Deck]] – from your mistakes\n- [[Weekly Interleaved Deck]] – a new mix of chapters every week\n- [[Trainer Mistakes Deck]] – from the trainers",
        pagefoot([("00 Home", "⌂ Home")]))
    out[E + "Practice Papers.md"] = tool_page("Practice Papers", "Exam Prep", f"{S['papers']} papers written for this course, each with a full mark scheme", [dv("grades", raw="{summary: true}"), S["paper_list"]],
                                          "A-level papers follow the OCR pattern: Paper 1 pure (100 marks, 2 hours), Paper 2 pure and statistics, Paper 3 pure and mechanics. Further Maths papers are Core Pure (75 marks). University papers are 80 marks, 2 hours. Chapter papers (CH01–CH62) test one chapter each. Type your working into the answer boxes: each part is auto-marked against the M/A/B mark scheme, the final answer is checked properly, and you can change any mark.", extra_css=(), tags=("oc/exam-prep",))
    out[E + "Mistake Log.md"] = tool_page("Mistake Log", "Exam Prep", "After marking a paper, add one line per dropped mark. Each mistake becomes a flashcard in the [[Missed Topics Deck]], together with related cards from that chapter.", [dv("mistakes")], extra_css=(), tags=("oc/exam-prep",))
    out[E + "Missed Topics Deck.md"] = tool_page("Missed Topics Deck", "Exam Prep", "Flashcards built from your Mistake Log", [dv("decks", {"make": "missed"})], extra_css=(), tags=("oc/exam-prep",))
    out[E + "Weekly Interleaved Deck.md"] = tool_page("Weekly Interleaved Deck", "Exam Prep", "A new mix of chapters every week", [dv("decks", {"make": "interleaved"})], extra_css=(), tags=("oc/exam-prep",))
    out[E + "Trainer Mistakes Deck.md"] = tool_page("Trainer Mistakes Deck", "Exam Prep", "Flashcards from everything you got wrong in the trainers", [dv("decks", raw='{make: "trainer"}')], extra_css=(), tags=("oc/exam-prep",))
    X = "09 Explore/"
    ex = dict(extra_css=("oc-tool", "oc-explore"), tags=("oc/explore",))
    out[X + "Graph Lab.md"] = tool_page("Graph Lab", "Explore", "Interactive graphs: move the sliders and watch the maths change", [dv("graph")],
                                    "Four labs. **Transformations**: y = a f(b(x − c)) + d with sliders, and the transformations listed in order. **Polar curves**: trace r = f(θ) and see the area swept. **Phase portraits**: a linear system with its eigenvalues and type of fixed point, or a nonlinear one; tap to start a trajectory. **Distributions**: binomial, Poisson, geometric, normal, exponential and uniform, with any probability shaded. Type your own functions the same way you type answers. Drag to move, scroll or use ＋ / － to zoom.", **ex)
    out[X + "Chapter Mind Maps.md"] = tool_page("Chapter Mind Maps", "Explore", "Each chapter as a mind map built from its Simple Notes, with links to the chapters it connects to.", [dv("mindmap")], **ex)
    out[X + "Study Ambience.md"] = tool_page("Study Ambience", "Explore", "A calm full-screen focus mode", [dv("ambience")], **ex)
    out[X + "Look and Feel.md"] = tool_page("Look and Feel", "Explore", "Accent colour, text size and page width", [dv("looks")], **ex)
    out[X + "Course Map.md"] = tool_page("Course Map", "Explore", "How the chapters build on each other, from A-level to the third year of a degree.", [S["course_map"]], **ex)
    # trainer pages
    TR = T + "Trainers/"
    for k, page, icon, desc, grp, script in TRAINERS:
        if script != "trainer":
            continue
        n = S["tr_counts"].get(k, 0)
        out[TR + page + ".md"] = tool_page(page, "Trainers", f"{desc} · {n:,} in the pool · {grp}", [dv("trainer", {"id": k}), keys], S["tr_about"].get(k, ""))
    out[TR + "Step-by-Step Walkthroughs.md"] = tool_page("Step-by-Step Walkthroughs", "Trainers", f"One worked example for each of the {nch} chapters, revealed a step at a time · Understanding", [dv("walk")],
        "Read the question, then think about each prompt before you reveal the step. Try the whole question yourself first if you can: press *Show the answer only* to check. Mark each walkthrough as *Got it* or *Again* and the ones you found hard come back first.")
    return out
