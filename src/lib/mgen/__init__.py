from .core import GENS, make, make_from, Q
from . import pure
for _m in ("statmech", "further", "year1", "year2", "year3"):
    try:
        __import__(f"{__name__}.{_m}")
    except ModuleNotFoundError as _e:
        if _m not in str(_e):
            raise
