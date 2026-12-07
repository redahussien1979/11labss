# Arabic question review — progress (7 Dec 2026)

Source: app/src/main/assets/questions_ar.json (copy: questions_ar.orig.json). NOT yet changed in the app.
32 batches of ~147 questions in batches/. Rules for each batch: INSTRUCTIONS.md. Check a batch: python3 check_batch.py NN (script paths say /home/claude/arq; in this repo the files are at the root — run a copy with the path replaced)

Finished (first pass) — results in out/: batches 01–16 (2,352 questions).
Fixed by the main check: batch 01 ar-history-0091 answer index (Sargon) corrected.
Batch 11 (science, 147): ok 29 / fixed 116 / remove 2 (ar-science-0085, -0226); medium: -0152, -0169, -0178, -0211.
Batch 11 duplicates for owner: -0088/-0096 (adult teeth), -0092/-0100 (smallest bone), -0204/-0221 (Sputnik).
Batch 12: ok 24 / fixed 119 / remove 4 (0271, 0310, 0331, 0371); medium: 0276, 0306, 0317, 0323, 0351.
Batch 13: ok 38 / fixed 101 / remove 8 (0395, 0424, 0425, 0426, 0435, 0440, 0450, 0487); medium: 0386, 0414, 0430, 0470, 0489, 0494, 0497, 0501.
Batch 14: ok 19 / fixed 122 / remove 6 (0528, 0584, 0606, 0609, 0645, 0659); medium: 0525, 0605, 0629.
Batch 16 (sports, 147): ok 37 / fixed 109 / remove 1 (0022); medium: 0020, 0037, 0060. Wrong answers fixed: 0069 (1991 host China), 0109 (first international = Scotland), 0124 (Wüst 13 medals), 0146 (Ferrer ~$31.5M); 0086 rewritten (Spain won 2026 World Cup 1-0 v Argentina).
Batch 16 duplicates for owner: 0082/0087 (France 1998 host), 0097/0105/0126 (Spain 2010), 0042/0129 (first WC 1930), 0110/0137 (2022 knockout teams), 0016/0050 (2006 final).
Note: World Cup 2026 is finished (Spain champions; Mbappé Golden Boot 10, WC all-time top scorer) — date facts that 2026 changed.
Many duplicates in science (adult teeth, Armstrong, Sputnik, Fleming, diamond, Venus temp...) — noted in each 'changes' field; owner to decide at review.
Still to do (first pass): batches 17–32.
After that: second independent check of every changed / medium / low / remove question,
then a review sheet for the owner to approve, then apply to questions_ar.json.
Owner decisions: 4 options for every question; 2-sentence MSA explanations; one batch (or two) at a time to save usage;
Hijri years currently written «ه» (owner may prefer «هـ» — decide at the end).
