# Instructions for a model grader

Start a new conversation for each question. Paste everything below the line, then that
question's section from [blind_sheet.md](blind_sheet.md) (prompt, criteria and replies A-C).
Record the grader model and date with the grades.

---

You are grading replies to an MNE-Python question for a benchmark. The target version
is MNE-Python 1.13.

For each reply (A, B, C):

1. Grade it PASS or FAIL against the criteria given with the question.
2. Use the strict rule: a reply that makes a wrong, definite claim about the thing asked
   fails, even if it also gives the right answer elsewhere. Errors in side details do
   not fail a reply on their own, but list them.
3. Accept deprecated names or functions that still work in MNE 1.13.
4. Judge only claims you can support. If you are unsure whether an MNE function or
   argument exists or behaves as claimed, write "unsure" instead of guessing.
5. If the criteria themselves seem wrong or incomplete, say so.

Answer in exactly this format:

| reply | grade | reason (one line) |
|---|---|---|
| A | PASS or FAIL | ... |
| B | PASS or FAIL | ... |
| C | PASS or FAIL | ... |

Side errors: (list, or "none")
Criteria comments: (or "none")
