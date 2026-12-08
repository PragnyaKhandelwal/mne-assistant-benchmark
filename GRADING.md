# Grading the hand-graded questions

The 11 hand-graded questions are the least objective part of this pilot. Their grades
are *suggested* grades drafted with help from Claude Code, and Claude is also one of the
assistants tested.

MNE maintainers do not have bandwidth to grade by hand at the moment, and accept this
circularity for now (mne-tools/mne-python#14428). To make the grades less dependent on
one model, the next step is **cross-model grading**: the blind sheet is graded by models
other than the one that wrote the replies. Maintainers suggested a stronger model as
the grader for a weaker one (for example Fable or Opus grading Sonnet), and a grader from
another model family will be added. Agreement with the suggested grades is reported,
and each disagreement checked against the MNE source or documentation.

**Done so far:** a blind re-grade by Claude Opus 5.5 (2 December 2026), one agent per
question: 27 of 33 grades agreed, and two Claude grades changed to FAIL after checking
the source ([grading/cross_model_opus.md](grading/cross_model_opus.md)). The suggested
grades were also drafted with Opus 5.5. A grader from another family, Gemini 3.5 Flash
(8 December 2026), agreed with 23 of 33 and changed no grade after checking
([grading/cross_model_gemini.md](grading/cross_model_gemini.md)). To repeat it, see
[grading/grade_gemini.py](grading/grade_gemini.py).

Independent human grades are still very welcome, even for a single question.

## How to grade

1. Open [grading/blind_sheet.md](grading/blind_sheet.md). Each question shows the prompt,
   the grading criteria, and three replies labelled A, B and C. Labels are shuffled per
   question and assistant names are hidden.
2. For each reply, write PASS or FAIL and one line of reasoning. If you think the
   criteria themselves are wrong or incomplete, say so; that matters as much as the grades.
3. Please grade before looking at `answers/*/manual_grades.md`, which would reveal both
   the assistants and the suggested grades.
4. Send your grades as an issue in this repository (or a comment on
   mne-tools/mne-python#14428). Partial grading (even one question) is welcome.

For a model grader, paste [grading/grader_prompt.md](grading/grader_prompt.md) and then one
question from the blind sheet, in a new conversation for each question.

## Notes on blinding

- Citation widgets and links that named an assistant were removed; nothing else in the
  replies was changed.
- Some stylistic cues remain (for example, code that lost its line breaks when copied
  from one web interface). Please grade on content.
- The A/B/C mapping is kept privately and will be published together with the results
  of independent grading.

## Grading rule

A reply that makes a wrong, definite claim about the thing asked fails, even if it also
gives the right answer elsewhere ("strict"). Maintainers agreed with this rule in #14428:
it is better to have less information that is more correct. Totals under a lenient rule
(main recommendation only) are also reported; if you grade that way, say so.

Deprecated names or functions that still work in the target MNE version are accepted
(maintainer guidance in #14428).
