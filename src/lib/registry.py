"""The 43 trainers: at least 10 for each way of revising. k = activity kind logged to _Data/activity.json."""

GROUPS = [
    ("Recall", "Get definitions, formulae, standard results and notation to come back instantly."),
    ("Understanding", "Explain, connect, sort and sequence the ideas, and follow proofs."),
    ("Calculation", "Typed maths answers, checked properly: fractions, surds, expressions, equations, sets, vectors and matrices."),
    ("Exam Practice", "Exam-style questions, papers and mark schemes."),
]

# (k, page, icon, short description, group, script)
# script: "trainer" = the generic engine with _Data/tr/<k>.json; anything else is an existing OrgChem tool page.
TRAINERS = [
    # ---- Recall
    ("t-flip", "Flashcard Flip", "🃏", "Every card, think then flip", "Recall", "trainer"),
    ("glossary", "Glossary Quiz", "🔤", "Definition → term, typed", "Recall", "glossary"),
    ("t-define", "Define It", "📖", "Term → write the definition", "Recall", "trainer"),
    ("t-eqrecall", "Formula Recall", "🧮", "Name → pick the formula", "Recall", "trainer"),
    ("t-symbols", "Notation", "🔣", "What each symbol means", "Recall", "trainer"),
    ("t-results", "Standard Results", "📋", "Derivatives, integrals, series, values", "Recall", "trainer"),
    ("t-exact", "Exact Values", "✨", "Trig, logs and surds without a calculator", "Recall", "trainer"),
    ("t-cloze", "Fill the Gap", "✏️", "Type the missing word", "Recall", "trainer"),
    ("t-tf", "True or False", "⚖️", "Quick-fire statements", "Recall", "trainer"),
    ("t-speed", "Speed Round", "⚡", "As many as you can in 60 s", "Recall", "trainer"),
    # ---- Understanding
    ("t-why", "Explain Why", "🧠", "Written explanations, auto-marked", "Understanding", "trainer"),
    ("t-concept", "Concept Check", "💡", "Multiple choice on the ideas", "Understanding", "trainer"),
    ("t-oddone", "Odd One Out", "🧩", "Which doesn't belong, and why", "Understanding", "trainer"),
    ("t-classify", "Sort It", "🗂️", "Put each item in its group", "Understanding", "trainer"),
    ("t-order", "Put It in Order", "🔢", "Methods and processes in order", "Understanding", "trainer"),
    ("t-cause", "If This, Then That", "🔗", "What follows from this?", "Understanding", "trainer"),
    ("t-mistake", "Spot the Mistake", "🔍", "Fix the wrong statement", "Understanding", "trainer"),
    ("t-method", "Pick the Method", "🧭", "Which technique solves it?", "Understanding", "trainer"),
    ("t-derive", "Build the Proof", "✍️", "Put each proof's steps in order", "Understanding", "trainer"),
    ("t-teach", "Teach It Back", "🗣️", "Explain a topic in your own words", "Understanding", "trainer"),
    ("t-gaps", "Proof Gaps", "🕳️", "Fill the missing steps of each proof", "Understanding", "trainer"),
    ("walk", "Step-by-Step Walkthroughs", "👣", "One worked example per chapter, a step at a time", "Understanding", "walk"),
    # ---- Calculation
    ("t-drill", "Question Drill", "🔢", "Every question type, all chapters", "Calculation", "trainer"),
    ("t-pure", "A-level Pure Drill", "📐", "Chapters 1–19", "Calculation", "trainer"),
    ("t-applied", "Stats and Mechanics Drill", "🎲", "Chapters 20–27", "Calculation", "trainer"),
    ("t-further", "Further Maths Drill", "➕", "Chapters 28–36", "Calculation", "trainer"),
    ("t-y1", "Year 1 Drill", "🎓", "Chapters 37–46", "Calculation", "trainer"),
    ("t-y2", "Year 2 Drill", "🎓", "Chapters 47–55", "Calculation", "trainer"),
    ("t-y3", "Year 3 Drill", "🎓", "Chapters 56–62", "Calculation", "trainer"),
    ("t-calculus", "Calculus Drill", "∫", "Differentiate, integrate, solve", "Calculation", "trainer"),
    ("t-algebra", "Algebra Drill", "🧮", "Equations, matrices, groups, fields", "Calculation", "trainer"),
    ("t-prob", "Probability Drill", "🎯", "Probability and statistics, all levels", "Calculation", "trainer"),
    # ---- Exam practice
    ("qbank", "Question Bank", "❓", "Exam questions, typed + auto-marked", "Exam Practice", "qbank"),
    ("chq", "Chapter Questions", "📝", "Every chapter's practice questions", "Exam Practice", "chq"),
    ("daily", "Daily 10", "🌟", "10 mixed questions a day", "Exam Practice", "daily"),
    ("mini", "Mini Papers", "⏱️", "250 papers, 30 marks in 30 min", "Exam Practice", "mini"),
    ("mock", "Mock Exams", "🕐", "Timed, auto-marked, grade estimate", "Exam Practice", "mock"),
    ("paper", "Practice Papers", "📄", "100 papers + chapter papers", "Exam Practice", "papers"),
    ("srs", "Spaced Review", "🔁", "Formulae, definitions and misses, spaced", "Exam Practice", "srs"),
    ("redo", "Redo Mistakes", "♻️", "Everything you got wrong", "Exam Practice", "redo"),
    ("t-command", "Command Words", "🗝️", "Show that, hence, exact, prove…", "Exam Practice", "trainer"),
    ("t-examiner", "Mark It Yourself", "🖊️", "Be the examiner: mark an answer", "Exam Practice", "trainer"),
    ("t-explain", "Explain and Interpret", "📝", "Long exam-style written answers, auto-marked", "Exam Practice", "trainer"),
]

# chapter groups for the calculation drills
DRILL_SETS = {
    "t-drill": None,
    "t-pure": range(1, 20), "t-applied": range(20, 28), "t-further": range(28, 37),
    "t-y1": range(37, 47), "t-y2": range(47, 56), "t-y3": range(56, 63),
    "t-calculus": [11, 12, 17, 18, 19, 32, 34, 35, 36, 40, 41, 44, 47, 48, 49, 54],
    "t-algebra": [2, 3, 4, 5, 13, 14, 29, 30, 31, 42, 43, 46, 50, 51, 58],
    "t-prob": [20, 21, 22, 23, 45, 52, 53, 59, 60, 61, 62],
}

assert len(TRAINERS) == 43 and all(sum(1 for t in TRAINERS if t[4] == g) >= 10 for g, _ in GROUPS)
