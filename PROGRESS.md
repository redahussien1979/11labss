# Arabic question review — progress (7 Dec 2026)

Source: app/src/main/assets/questions_ar.json (copy: questions_ar.orig.json). NOT yet changed in the app.
32 batches of ~147 questions in batches/. Rules for each batch: INSTRUCTIONS.md. Check a batch: python3 check_batch.py NN (script paths say /home/claude/arq; in this repo the files are at the root — run a copy with the path replaced)

Finished (first pass) — results in out/: batches 01–18 (2,646 questions).
Fixed by the main check: batch 01 ar-history-0091 answer index (Sargon) corrected.
Batch 11 (science, 147): ok 29 / fixed 116 / remove 2 (ar-science-0085, -0226); medium: -0152, -0169, -0178, -0211.
Batch 11 duplicates for owner: -0088/-0096 (adult teeth), -0092/-0100 (smallest bone), -0204/-0221 (Sputnik).
Batch 12: ok 24 / fixed 119 / remove 4 (0271, 0310, 0331, 0371); medium: 0276, 0306, 0317, 0323, 0351.
Batch 13: ok 38 / fixed 101 / remove 8 (0395, 0424, 0425, 0426, 0435, 0440, 0450, 0487); medium: 0386, 0414, 0430, 0470, 0489, 0494, 0497, 0501.
Batch 14: ok 19 / fixed 122 / remove 6 (0528, 0584, 0606, 0609, 0645, 0659); medium: 0525, 0605, 0629.
Batch 16 (sports, 147): ok 37 / fixed 109 / remove 1 (0022); medium: 0020, 0037, 0060. Wrong answers fixed: 0069 (1991 host China), 0109 (first international = Scotland), 0124 (Wüst 13 medals), 0146 (Ferrer ~$31.5M); 0086 rewritten (Spain won 2026 World Cup 1-0 v Argentina).
Batch 16 duplicates for owner: 0082/0087 (France 1998 host), 0097/0105/0126 (Spain 2010), 0042/0129 (first WC 1930), 0110/0137 (2022 knockout teams), 0016/0050 (2006 final).
Batch 17 (sports, 147): ok 30 / fixed 116 / remove 1 (0205); medium: 0171, 0175, 0198, 0255, 0263, 0267, 0268, 0270, 0282; low: 0295. Wrong/outdated answers fixed: 0154 & 0190 (Messi WC matches record), 0158/0236 (Phelps 23 gold/28 total), 0180 (Algeria 2-1), 0210 (Everest: Jordan Romero), 0270 (largest stadium), 0287 (Serena 11 by 2009), 0289 (Australian Open), 0291 (Milner broke Barry record 2026).
Batch 17 duplicates for owner: 0197/0281 (Kilius/Bäumler), 0227 & 0271 & 0296 (first WC 1930), 0248 (Fontaine, = b16 0140), 0199 (Milla, = b16 0029), 0174 & 0188 & 0293 (first titles), 0153/0158/0183/0236/0297 (Phelps).
Batch 18 (sports, 147): ok 33 / fixed 107 / remove 7 (0299, 0310, 0316, 0348, 0373, 0402, 0427); medium: 0308, 0339, 0354, 0355, 0375, 0379, 0417, 0421, 0429; low: (removes 0299, 0310). Wrong answers fixed: 0322 (PL started with 22 clubs), 0326 (WC top scorer now Mbappé 22), 0409 (FIFA Best 2020 = Lewandowski), 0436 (goal difference from 1970), 0418 (Paris 1900).
Batch 18 duplicates for owner: 0302/0359, 0330/0396, 0399/0405, 0315/0370, 0326/0364/0411 (top scorer, now distinct), 0376 (Phelps), 0340 (Berlin 1936).
Note: World Cup 2026 is finished (Spain champions; Mbappé Golden Boot 10, WC all-time top scorer) — date facts that 2026 changed.
Many duplicates in science (adult teeth, Armstrong, Sputnik, Fleming, diamond, Venus temp...) — noted in each 'changes' field; owner to decide at review.
Still to do (first pass): batches 19–32.
After that: second independent check of every changed / medium / low / remove question,
then a review sheet for the owner to approve, then apply to questions_ar.json.
Owner decisions: 4 options for every question; 2-sentence MSA explanations; one batch (or two) at a time to save usage;
Hijri years currently written «ه» (owner may prefer «هـ» — decide at the end).
