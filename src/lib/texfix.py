"""Make inline maths render reliably: Obsidian-style $...$ needs no space just inside the
dollars, tables need | written as \\vert inside maths, and cut-off text must not split a formula."""
import re

_DOLLAR = re.compile(r"(?<!\\)\$\$|(?<!\\)\$")


def _fix_segment(s, table):
    toks = [(m.start(), m.group()) for m in _DOLLAR.finditer(s)]
    singles = [p for p, t in toks if t == "$"]
    if not singles or len(singles) % 2:
        return s
    # skip $$...$$ spans: pair singles only outside them
    out, last, i, open_at = [], 0, 0, None
    in_dd = False
    for p, t in toks:
        if t == "$$":
            in_dd = not in_dd
            continue
        if in_dd:
            continue
        if open_at is None:
            open_at = p
        else:
            body = s[open_at + 1:p]
            new = body.strip()
            if table:
                new = new.replace("\\|", "\\Vert ").replace("|", "\\vert ")
            if new:
                out.append(s[last:open_at + 1] + new)
                last = p
            open_at = None
    out.append(s[last:])
    return "".join(out)


def fix_line(line):
    table = line.lstrip().startswith("|")
    if "$" not in line:
        return line
    if "`" in line:
        parts = line.split("`")
        return "`".join(_fix_segment(x, table) if i % 2 == 0 else x for i, x in enumerate(parts))
    return _fix_segment(line, table)


def fix_md(text):
    out, fence = [], False
    for ln in text.split("\n"):
        if ln.lstrip().startswith("```"):
            fence = not fence
            out.append(ln)
            continue
        out.append(ln if fence else fix_line(ln))
    return "\n".join(out)


def fix_obj(o):
    if isinstance(o, str):
        return "\n".join(fix_line(x) for x in o.split("\n")) if "$" in o else o
    if isinstance(o, list):
        return [fix_obj(x) for x in o]
    if isinstance(o, dict):
        return {k: fix_obj(v) for k, v in o.items()}
    return o


def in_math(s, i):
    """True if position i of s lies inside inline $...$ maths."""
    return len(re.findall(r"(?<![\\$])\$(?!\$)", s[:i])) % 2 == 1


def trunc(s, n, ell="…"):
    if len(s) <= n:
        return s
    cut = n
    for m in re.finditer(r"(?<!\\)\$\$.+?(?<!\\)\$\$|(?<![\\$])\$[^$]+?(?<!\\)\$", s):
        if m.start() < cut < m.end():
            cut = m.end() if (m.start() < 3 or m.end() - n < 60) else m.start()
            break
    cut = max(cut, 1)
    if cut >= len(s):
        return s
    return s[:cut].rstrip() + ell


def split_sentences(s, seps=".;", minlen=0):
    """Split after any char in seps followed by whitespace, but never inside $...$."""
    parts, cur_start = [], 0
    for m in re.finditer("[" + re.escape(seps) + r"](\s+)", s):
        if in_math(s, m.start()):
            continue
        parts.append(s[cur_start:m.start() + 1].strip())
        cur_start = m.end()
    parts.append(s[cur_start:].strip())
    return [p for p in parts if len(p) > minlen]
