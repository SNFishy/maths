---
cssclasses: ["oc-dash", "oc-site", "oc-home"]
tags: ["oc/home"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/decks", {silent: true})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/zhome")
```

## Exam countdown and weak spots
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/countdown")
```

## Everything in Maths
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/cards", {"items": [["Chapters", "📚", "62 chapters, A-level to Year 3"], ["Trainers", "🎯", "43 trainers · 31,421 drill questions"], ["Challenges", "🏔️", "12,500 new questions, levels 1–5"], ["Exam Prep", "📝", "162 papers, 250 mini papers"], ["Look Up", "🔎", "Formula book, tables, spec"], ["Explore", "🧭", "Mind maps and the course map"], ["Progress", "🏆", "Level, badges, quests"]]})
```
