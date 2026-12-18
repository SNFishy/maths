"""Challenges: 25 topics x 500 new questions, difficulty 1-5 (100 per level).
Every template here is new (none of the drill/question-bank generators is reused) and the build drops any question whose
text matches anything elsewhere on the site. Difficulty: 1 routine, 2 standard exam, 3 harder exam / Further,
4 multi-step (STEP/MAT style), 5 university / olympiad flavour."""
from .base import TOPICS, T, build
from . import t_pure, t_calc, t_more, t_extra
