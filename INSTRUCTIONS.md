# Arabic trivia question review — instructions for each helper

You review one batch of Arabic multiple-choice trivia questions from the Android app "معرفة – Marifa Quiz".
The owner's top priority is ACCURACY. A wrong answer in the app is the worst possible outcome.

## Input
`/home/claude/arq/batches/batch_NN.json` — a JSON list of questions:
`{"id", "category", "question", "options": [...2-4 strings], "answer": <0-based index of the correct option>, "explanation"}`
Categories: history (تاريخية), science (علمية), sports (رياضية), general (عامة), religion (لغة ودين — Arabic language and Islam).

## Output
Write `/home/claude/arq/out/batch_NN.json`: a JSON list with exactly one object per input question, in the same order:

```json
{
  "id": "same id",
  "verdict": "ok" | "fixed" | "remove",
  "question": "final question text",
  "options": ["exactly 4 strings"],
  "answer": 0,
  "explanation": "two sentences in Arabic",
  "changes": "short English note of every change made, or empty string",
  "confidence": "high" | "medium" | "low",
  "sources": ["URLs you used to verify, if any"]
}
```
Write valid UTF-8 JSON with `ensure_ascii=False` (use Python to write the file). Then run the check at the end of this file and fix anything it reports.

## What to do for EVERY question
1. **Verify the correct answer.** Is the option at `answer` truly correct? If you are not certain from solid knowledge, verify with WebSearch/WebFetch (prefer authoritative sources: encyclopedias, official bodies, peer-reviewed or well-known references; for Islam: Qur'an text and mainstream tafsir/hadith references). If the marked answer is wrong and another option is right, change `answer`. If none is right, correct the option text. Record it in `changes`.
2. **Check every wrong option is really wrong.** If a "wrong" option is also correct or arguably correct, replace it with a clearly wrong one.
3. **Check the question itself**: one unambiguous correct answer; facts that can change over time must be dated, e.g. add «حتى عام 2026» (only if the fact is true as of 2026 — verify it); fix factual errors inside the question text.
4. **Make exactly 4 options.** If the question has 2 or 3 options, add new wrong options: plausible, same type and style as the others (same kind of name/number/place), clearly and verifiably wrong, not duplicates. Keep the existing options' order; append new ones at the end; keep `answer` pointing to the correct option. For yes/no or true/false questions (صح/خطأ, نعم/لا) that cannot have 4 sensible options, rewrite the question into a normal 4-option question with the same fact — or, if impossible, set verdict "remove" and explain.
5. **Language and punctuation (Modern Standard Arabic):** Arabic comma «،» (not ","; a comma inside numbers like 1,000 is fine), Arabic question mark «؟» at the end of questions, no double punctuation (".؟", "؟؟"), no kashida «ـ», Arabic letters ي/ك not Persian ی/ک, single spaces, correct hamzas and spelling. Do not change wording that is already correct. Keep questions concise; a question longer than about 3 lines on a phone (≈ 25 words) should be shortened without changing its meaning.
6. **Explanation:** exactly two short sentences in clear MSA (about 15–40 words total). Sentence 1 states why the answer is correct; sentence 2 adds one accurate, relevant piece of context. Only facts you are sure of. No copying from websites. Do not start with «الإجابة الصحيحة هي». End each sentence with «.».
7. **verdict:** "ok" if the only change is adding the explanation (and nothing else), "fixed" if anything else changed (including added options, punctuation), "remove" only for questions that cannot be made correct and unambiguous (keep its fields as close to the original as possible and explain in `changes`).
8. **confidence:** "high" only when you are certain the final answer is correct and all wrong options are wrong; otherwise "medium"/"low" and say why in `changes`. Never guess. Low confidence is far better than a confident mistake.

Religious content: be accurate and respectful; use mainstream Sunni scholarship as the reference where the question assumes it; if scholars genuinely differ on the answer, mark confidence "low" and note it.

## Final check (run it, fix errors, run again until it prints OK)
```bash
python3 -I /home/claude/arq/check_batch.py NN
```
When finished, reply with ONLY: the batch number, counts of ok/fixed/remove, counts of high/medium/low confidence, and the ids of any question with medium/low confidence or verdict remove.

## Working rules for each chat (to save time and credit — quality rules above stay the same)
- Read PROGRESS.md first, then this file. Do ONE or TWO batches per chat, then stop and report. The owner starts a new chat for the next batches.
- Paths: if working from the GitHub repo, use `arabic_review/batches/batch_NN.json` and write to `arabic_review/out/batch_NN.json` (adjust the check command path accordingly).
- Read the batch with a short script and print only id, question, options and answer — never print whole files or other batches into the chat.
- Every question (ok, fixed and remove) gets its own two-sentence explanation as in rule 6 — no exceptions.
- Keep `changes` notes short (a few words each).
- Removed questions with fewer than 4 options: pad with placeholder options only to pass the format check, and say so in `changes`.
- After the batch passes the check: save `out/batch_NN.json`, add one line to PROGRESS.md (counts, remove ids, medium/low ids), and update "Still to do".
- Never change questions_ar.json — it changes only after the owner approves the final review sheet.
