# Unit 5 practice-exam generator

Python builds the HTML, Playwright/Chromium paginates it and prints the A4 PDF.

- `lessons/lN.py` – questions for lesson N (book items, HOT items with answers, added medium/hard questions with computed `assert`s)
- `lessons/cN.py` – crop boxes of the book figures; `img/` – the cropped figures
- `lib.py`, `paginate.js`, `style.css`, `render.py` – layout engine; `build_one.py N` builds one lesson

The scripts use absolute paths to the original work folder (`SCR`/`HERE` in `lib.py`/`render.py`) and expect the book PDF
rendered to PNG there; adjust those paths before re-running.
