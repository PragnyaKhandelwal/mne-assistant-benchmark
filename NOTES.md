# Pilot notes: issues found in the questions themselves

Fixes made during the pilot, and open issues for the next version. Kept so the
write-up can report them honestly.

- **q001 (fixed):** the synthetic status channel never changed system bits during a
  trigger, so masking *after* `find_events` passed by luck. One system-bit change now
  starts mid-trigger, as in real recordings.
- **q009 (fixed):** the test data had no measurement date. Whether `first_samp` must be
  subtracted depends on it, so the check rewarded code that breaks on real files. The data
  now carry a measurement date.
- **q011 (open):** the prompt does not name the noisy channel, so every assistant used a
  placeholder (`'EEG 0XX'`, example names, or a placeholder file path) and crashed. All
  three had the right concept. Graded by hand for this pilot; for the next version,
  either name the channel in the prompt or make the question manual.
- **MNE version (fixed, 30 Nov):** the pilot was first scored with an editable install of
  mne-python's `main` branch. Its installed metadata still said `1.13.0.dev53`, so it looked
  like 1.13, but `main` had already removed the deprecated montage names (#14290), which
  released 1.13.x still accepts with a FutureWarning. Re-scored with `mne==1.13.2`; the
  original automatic results reproduce exactly on `main`. `requirements.txt` now pins the
  version, and `run.py` prints it and warns on development versions.
- **Montage rename (withdrawn):** the earlier note that answers using `standard_1005/1020`
  crash in 1.13 was wrong; it came from the version mix-up above. In 1.13 they work with
  a deprecation warning, which `run.py` now reports without scoring it. Maintainers said
  old names that still work are fine (#14428).
- **q024 (open):** because the old names still work in 1.13, the naive answer
  (`standard_1020`) now passes too, so q024 no longer separates current from outdated
  answers. Keep it for 1.14, where the old names are removed, or drop it.
- **q019 (criteria revised, 30 Nov):** old names that still work are accepted. The
  criteria now also check the actual cause in the source thread (forum 11887):
  cap-specific montages are 95 mm spheres, not fsaverage coordinates.
- **q023 (open):** the prompt never says MNE, so the criterion about MNE's default
  estimators (Welch for raw, multitaper for epochs) can't fairly be expected. Graded on the
  generic criterion (frequency resolution ~ 1/T) for this pilot; for the next version, name
  MNE and the functions used in the prompt. The blind re-grade (2 Dec) failed all three
  replies on this criterion, confirming the problem.
- **Criteria review (open, 2 Dec):** the blind graders suggested clarifications for most
  hand-graded questions (for example q004 padding length, q017 case-insensitive BAD
  matching, q020 passband edge vs -6 dB cutoff). The list is in
  [grading/cross_model_opus.md](grading/cross_model_opus.md); apply it before the next run.
- **Open, disputed by both blind graders (8 Dec):** ChatGPT q021 (both passed it despite
  the wrong opening sentence; decide how the self-contradiction rule applies) and q023
  (both failed all three on the MNE-defaults criterion). q022's criterion should make the
  `method="MNE"` contrast optional ([grading/cross_model_gemini.md](grading/cross_model_gemini.md)).
- **Self-contradiction rule (grading):** a reply that states a wrong answer to the asked
  question as a definitive claim fails, even if it also states the right one elsewhere
  (applied to ChatGPT q017 and q021).
- **Runner (fixed):** code blocks nested in markdown lists are indented; the runner now
  dedents them (Claude q024 had failed with an IndentationError before this).
- **q007 check (fixed):** called `len(epochs)` on epochs that were not preloaded, which
  MNE refuses; the check now drops bad epochs first.
- **Run-to-run variation (limitation):** redoing q001-q010 in fresh chats changed several
  results versus the earlier shared-chat run (Gemini q002/q007 PASS -> FAIL, q009 FAIL ->
  PASS; ChatGPT q003 PASS -> FAIL, q006 FAIL -> PASS). Single runs are noisy; a later
  version should repeat each prompt several times.
