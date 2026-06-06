# Learning Python (for a Java + Symfony developer)

Goal: get genuinely comfortable with Python, then build REST APIs in **Flask** and **FastAPI**.

You already know: OOP, types, MVC, routing, dependency injection, ORMs, HTTP.
You do NOT need to relearn those ideas — only how Python expresses them.

---

## The Path

### Part A — The Language
- [x] **00** — Setup, running Python, the REPL
- [x] **01** — Variables, types, operators        ← `01_variables.py`
- [x] **02** — Strings & f-strings                 ← `02_strings.py`
- [x] **03** — Collections: list, tuple, dict, set ← `03_collections.py`
- [x] **04** — Control flow + comprehensions       ← `04_control_flow.py`
- [ ] **05** — Functions (args, kwargs, type hints) ← `05_functions.py`  ← YOU ARE HERE
- [ ] **06** — Modules, imports, pip, virtualenvs
- [ ] **07** — Classes & OOP (+ dataclasses)
- [ ] **08** — Error handling (try/except)
- [ ] **09** — Files & JSON
- [ ] **10** — Type hints in depth + Pydantic

### Part B — The Frameworks
- [ ] **11** — Async basics (why FastAPI is async)
- [ ] **12** — Flask: your first REST API
- [ ] **13** — FastAPI: your first REST API
- [ ] **14** — Project structure, DB, the real-world layout

---

## How to use this
1. Open the lesson file for the module.
2. Read the comments top to bottom.
3. Run it:  `python3 learn-python/01_variables.py`
4. Do the EXERCISES at the bottom (they're commented out).
5. Come back and tell me when done — I'll check your work and unlock the next one.

## Java/PHP → Python cheat reference
| You know                | In Python                          |
|-------------------------|------------------------------------|
| `System.out.println`/`echo` | `print()`                      |
| `String name = "x";`    | `name = "x"`  (no type keyword)    |
| `{ ... }` blocks        | indentation (4 spaces)             |
| `;` line endings        | newline (no semicolons)            |
| `null`                  | `None`                             |
| `true` / `false`        | `True` / `False`                   |
| `composer` / `maven`    | `pip`                              |
| `composer.json`/`pom.xml` | `requirements.txt` / `pyproject.toml` |
| `//` comment            | `#` comment                        |
