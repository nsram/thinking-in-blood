# r01 — Editorial review

Revision of the first review edition of *Thinking in Blood*, 30 December 2026. The Blood baseline is unchanged at 0.0.25.

This log records the 193 suggested edits from the editorial review (Muse), applied chapter by chapter. Each entry gives the edit number within its section, as numbered in the review, and its outcome.

## Summary

- Suggested edits: 193. By the review's own severity tags: 27 Must fix, 121 Should fix, 45 Optional. (The review's header states the same totals.)
- Applied as written: 164
- Applied with adjustment: 29
- Skipped: 0
- Pending: 0
- Disagree (not applied as harmful): 0. Every edit was kept.

Adjustments were mechanical: the review quoted rendered text, so bold, italics, links, table pipes, figure markers and the glossary source format were kept, backticks in the suggestions were written as the source's tildes, and two insertion instructions were turned into inserted lines. Bracketed editorial notes in the replacement text, such as "[adds a clause — ...]", were not copied into the book.

## Blood behavior: `let` and reassignment

Cross-chapter issue 1 asked whether a plain `let` binding can be reassigned or needs `mut`. The Blood-language check, recorded in `blood-verify-results.md` (native `blood 0.0.25`, cross-checked with @sigmasd/blood-wasm 0.0.25), settles it: a plain `let` binding can be reassigned with `=` and compound operators such as `+=` and `*=`, and no `mut` marker is used for local bindings. `mut` marks mutable parameters, closure parameters, and the arguments passed to them, and `let mut` is rejected (`old_syntax: `let mut` was removed; write `let` instead`). Listings 2.2, 3.2, 3.5, 13.1, 13.2, 20.1, 20.2 and 25.1 compile and pass as written, so listing mutability is unchanged.

The same check covered the 90 items in the review's consolidated Verify list: 70 confirmed, 0 wrong, and 20 historical or source items not checked. No suggested edit depended on a behavior that turned out to be wrong.

Before that file was available, the same question was also checked here with @sigmasd/blood-wasm 0.0.25 (the package vendored in nsram/blood-notebook), one input at a time in a fresh session, with the same result:

```text
let count = 17u64      => quiet
count = count + 1      => quiet
count                  => value 18

let n = 1u64           => quiet
n += 1                 => quiet
n                      => value 2

let left = 123u64      => quiet
left = left / 10       => quiet
left                   => value 12

let next = 0u64        => quiet
next = (next + 1) % 3  => quiet
next                   => value 1

let mut m = 1u64       => error: old_syntax: `let mut` was removed; write `let` instead (locals are mutable until borrowed)
mut k = 1u64           => error: syntax_error: `mut` can't start this expression: it goes before a parameter, an argument (`f(mut x)`) or a loop's list (`for x in mut xs`) ...
```

## Listing line-number gutter

The production note's gutter shading was applied in `tools/book.css`, with two changes. The `::before` pseudo-element is laid out as content-box in Chrome, so the existing 1.7em width holds two digits with room to spare and was left alone. The suggested 2.55em band was too wide: code starts 2.43em into the listing on screen, so the band now ends at 2.46em on screen and at 2.10em in print, where the number padding is smaller. The vertical rule is a border on the number's `::before` rather than a stop in the background gradient, so it stays visible when backgrounds are not printed. The band is continuous down each listing, and wrapped continuation lines start at the code column, outside the band.

## Earlier release

The README says to preserve each earlier release before switching compiler versions. This revision keeps Blood 0.0.25, so no copy of the 29 December 2026 HTML and PDF was added under `revisions/`. That edition remains in the repository history at commit 5b8bf05.

## Edits by section

### Preface — Before the first line (c00)

- Edit 1 (Should fix): applied.
- Edit 2 (Should fix): applied.
- Edit 3 (Optional): applied.

### Part I opener — Beginnings (p0)

- Edit 1 (Should fix): applied.

### Chapter 1 — From Instructions to Programs (c01)

- Edit 1 (Must fix): applied.
- Edit 2 (Should fix): applied.
- Edit 3 (Should fix): applied.
- Edit 4 (Optional): applied.

### Chapter 2 — Values, Types, Expressions and Decisions (c02)

- Edit 1 (Must fix): applied.
- Edit 2 (Should fix): applied-with-adjustment. Suggestion used backticks; matched the source tildes and wrote the replacement with tildes.
- Edit 3 (Should fix): applied.
- Edit 4 (Should fix): applied-with-adjustment. Suggestion used backticks; matched the source tildes and wrote the replacement with tildes.
- Edit 5 (Should fix): applied.
- Edit 6 (Optional): applied.

### Chapter 3 — Recursion and Loops (c03)

- Edit 1 (Must fix): applied.
- Edit 2 (Should fix): applied.
- Edit 3 (Should fix): applied.
- Edit 4 (Should fix): applied.
- Edit 5 (Optional): applied.
- Edit 6 (Optional): applied.

### Part II opener — Representing the World (p1)

- Edit 1 (Should fix): applied.

### Chapter 4 — Making Data Meaningful (c04)

- Edit 1 (Must fix): applied.
- Edit 2 (Should fix): applied.
- Edit 3 (Should fix): applied-with-adjustment. Suggestion used backticks; matched the source tildes and wrote the replacement with tildes.
- Edit 4 (Should fix): applied.
- Edit 5 (Optional): applied-with-adjustment. Original quoted the rendered caption "Fig. 4.1 ..."; matched the caption text in the @sum figure line.

### Chapter 5 — Recognizing Patterns (c05)

- Edit 1 (Must fix): applied.
- Edit 2 (Should fix): applied.
- Edit 3 (Should fix): applied.
- Edit 4 (Should fix): applied.
- Edit 5 (Should fix): applied.
- Edit 6 (Optional): applied.

### Chapter 6 — When Functions Become Data (c06)

- Edit 1 (Must fix): applied.
- Edit 2 (Should fix): applied.
- Edit 3 (Should fix): applied.
- Edit 4 (Should fix): applied.
- Edit 5 (Should fix): applied.
- Edit 6 (Should fix): applied.
- Edit 7 (Optional): applied.

### Part III opener — Managing Complexity (p2)

- Edit 1 (Should fix): applied.

### Chapter 7 — Who Owns What? (c07)

- Edit 1 (Should fix): applied.
- Edit 2 (Should fix): applied.
- Edit 3 (Should fix): applied.
- Edit 4 (Should fix): applied.
- Edit 5 (Should fix): applied.

### Chapter 8 — When Things Go Wrong (c08)

- Edit 1 (Should fix): applied.
- Edit 2 (Should fix): applied.
- Edit 3 (Should fix): applied-with-adjustment. Suggestion used backticks; matched the source tildes and wrote the replacement with tildes.
- Edit 4 (Must fix): applied.
- Edit 5 (Optional): applied.

### Chapter 9 — Effects, Capabilities and Services (c09)

- Edit 1 (Optional): applied.
- Edit 2 (Should fix): applied.
- Edit 3 (Must fix): applied.
- Edit 4 (Should fix): applied.

### Chapter 10 — Algebraic Effects and Handlers (c10)

- Edit 1 (Should fix): applied.
- Edit 2 (Should fix): applied.
- Edit 3 (Must fix): applied.
- Edit 4 (Should fix): applied.
- Edit 5 (Should fix): applied.
- Edit 6 (Optional): applied.

### Chapter 11 — Doing Many Things at Once (c11)

- Edit 1 (Should fix): applied.
- Edit 2 (Should fix): applied.
- Edit 3 (Optional): applied.
- Edit 4 (Must fix): applied-with-adjustment. Original omitted the bold markers around "Concurrency"; matched the source line and kept the bold.
- Edit 5 (Must fix): applied.

### Chapter 12 — Processes, Threads and Tasks (c12)

- Edit 1 (Should fix): applied.
- Edit 2 (Should fix): applied.
- Edit 3 (Should fix): applied.
- Edit 4 (Optional): applied.

### Chapter 13 — The Trouble with Shared State (c13)

- Edit 1 (Should fix): applied-with-adjustment. Original omitted the italics markers around "data race"; matched the source and kept the italics.
- Edit 2 (Should fix): applied-with-adjustment. Original omitted the bold markers around "critical section"; matched the source and kept the bold.
- Edit 3 (Should fix): applied.
- Edit 4 (Optional): applied.

### Chapter 14 — Communication and Coordination (c14)

- Edit 1 (Must fix): applied.
- Edit 2 (Must fix): applied.
- Edit 3 (Should fix): applied.
- Edit 4 (Should fix): applied.
- Edit 5 (Should fix): applied.
- Edit 6 (Optional): applied.

### Chapter 15 — Structured Concurrency and Effects (c15)

- Edit 1 (Must fix): applied.
- Edit 2 (Should fix): applied-with-adjustment. Original was the rendered table row with leading empty cells; matched the Markdown row.
- Edit 3 (Should fix): applied.
- Edit 4 (Should fix): applied.
- Edit 5 (Optional): applied.
- Edit 6 (Optional): applied.

### Chapter 16 — The Art of Parallel Algorithms (c16)

- Edit 1 (Must fix): applied.
- Edit 2 (Should fix): applied.
- Edit 3 (Should fix): applied.
- Edit 4 (Should fix): applied.
- Edit 5 (Should fix): applied.
- Edit 6 (Optional): applied.
- Edit 7 (Optional): applied.

### Part V opener — Trusting Programs (p4)

- Edit 1 (Should fix): applied.

### Chapter 17 — Making Illegal States Unrepresentable (c17)

- Edit 1 (Must fix): applied.
- Edit 2 (Should fix): applied.
- Edit 3 (Should fix): applied.
- Edit 4 (Should fix): applied.
- Edit 5 (Optional): applied.

### Chapter 18 — Testing and Confidence (c18)

- Edit 1 (Should fix): applied.
- Edit 2 (Should fix): applied.
- Edit 3 (Should fix): applied.
- Edit 4 (Should fix): applied.
- Edit 5 (Optional): applied.
- Edit 6 (Optional): applied.

### Chapter 19 — From Testing to Proof (c19)

- Edit 1 (Should fix): applied.
- Edit 2 (Should fix): applied.
- Edit 3 (Should fix): applied.
- Edit 4 (Should fix): applied.
- Edit 5 (Optional): applied-with-adjustment. Suggestion used backticks; matched the source tildes and wrote the replacement with tildes.

### Part VI opener — Thinking Computationally (p5)

- Edit 1 (Should fix): applied.
- Edit 2 (Should fix): applied.

### Chapter 20 — Digits in a Mirror (c20)

- Edit 1 (Must fix): applied.
- Edit 2 (Must fix): applied.
- Edit 3 (Must fix): applied.
- Edit 4 (Should fix): applied.
- Edit 5 (Should fix): applied.
- Edit 6 (Should fix): applied.
- Edit 7 (Optional): applied.

### Chapter 21 — The Return Trip (c21)

- Edit 1 (Must fix): applied.
- Edit 2 (Should fix): applied.
- Edit 3 (Should fix): applied.
- Edit 4 (Should fix): applied.
- Edit 5 (Should fix): applied.
- Edit 6 (Optional): applied.

### Chapter 22 — Two Sixes (c22)

- Edit 1 (Must fix): applied.
- Edit 2 (Should fix): applied.
- Edit 3 (Should fix): applied.
- Edit 4 (Should fix): applied.
- Edit 5 (Optional): applied.
- Edit 6 (Optional): applied.

### Chapter 23 — The Tree with Two Answers (c23)

- Edit 1 (Must fix): applied-with-adjustment. Original was the rendered table with leading empty cells; matched the Markdown table and added the two rows in Markdown form.
- Edit 2 (Should fix): applied.
- Edit 3 (Should fix): applied.
- Edit 4 (Should fix): applied.
- Edit 5 (Should fix): applied.
- Edit 6 (Optional): applied.

### Chapter 24 — The Same Question Twice (c24)

- Edit 1 (Must fix): applied.
- Edit 2 (Should fix): applied.
- Edit 3 (Should fix): applied.
- Edit 4 (Should fix): applied.
- Edit 5 (Optional): applied.
- Edit 6 (Optional): applied-with-adjustment. Replacement was an insertion instruction; inserted the new sentence as its own paragraph before the anchor "Why work backwards?".

### Chapter 25 — The Vanishing Maximum (c25)

- Edit 1 (Should fix): applied-with-adjustment. Original was the rendered table header with leading empty cells; matched the Markdown header.
- Edit 2 (Should fix): applied.
- Edit 3 (Should fix): applied.
- Edit 4 (Optional): applied.

### Chapter 26 — A Grid with No Last Column (c26)

- Edit 1 (Should fix): applied-with-adjustment. Replacement was an insertion instruction; inserted the three anchor lines before the loop line, indented to match the test body.
- Edit 2 (Should fix): applied.
- Edit 3 (Should fix): applied.
- Edit 4 (Optional): applied.
- Edit 5 (Optional): applied.

### Chapter 27 — The Last Seat (c27)

- Edit 1 (Should fix): applied.
- Edit 2 (Should fix): applied.
- Edit 3 (Optional): applied.
- Edit 4 (Optional): applied.
- Edit 5 (Optional): applied-with-adjustment. Original omitted the italics markers around "lose the reply"; matched the source and kept the italics.

### Closing — The next question (c28)

- Edit 1 (Should fix): applied.
- Edit 2 (Should fix): applied.
- Edit 3 (Should fix): applied.

### Appendix — Getting a local compiler (c29)

- Edit 1 (Must fix): applied.
- Edit 2 (Should fix): applied.
- Edit 3 (Should fix): applied.
- Edit 4 (Should fix): applied-with-adjustment. Original omitted the link around "PowerShell installer"; matched the source and kept the link.
- Edit 5 (Optional): applied.

### Appendix — Reading Blood notation (c30)

- Edit 1 (Should fix): applied.
- Edit 2 (Should fix): applied-with-adjustment. Suggestion used backticks; matched the source tildes and wrote the replacement with tildes.
- Edit 3 (Should fix): applied.
- Edit 4 (Should fix): applied.
- Edit 5 (Optional): applied.
- Edit 6 (Optional): applied.

### Appendix — A little mathematics (c31)

- Edit 1 (Should fix): applied.
- Edit 2 (Should fix): applied.
- Edit 3 (Should fix): applied.
- Edit 4 (Optional): applied.

### Appendix — Across languages (c32)

- Edit 1 (Must fix): applied.
- Edit 2 (Should fix): applied.
- Edit 3 (Should fix): applied-with-adjustment. Suggestion used backticks; matched the source tildes and wrote the replacement with tildes.
- Edit 4 (Optional): applied.
- Edit 5 (Optional): applied.

### Appendix — A historical atlas (c33)

- Edit 1 (Must fix): applied-with-adjustment. Original was the rendered entry without bold/link markup; matched the source, kept the bold and the existing link.
- Edit 2 (Should fix): applied-with-adjustment. Original was the rendered entry without bold markup; matched the source and kept the bold.
- Edit 3 (Optional): applied-with-adjustment. Original was the rendered entries without markup; matched the source paragraphs and swapped them with their bold and links intact.

### Appendix — Sources and further reading (c34)

- Edit 1 (Should fix): applied-with-adjustment. Original omitted link markup; matched the source and kept the link on the new wording.
- Edit 2 (Should fix): applied-with-adjustment. Original omitted link markup; matched the source and kept the links.

### Reference — Glossary and subject index (c35)

- Edit 1 (Must fix): applied-with-adjustment. Original was the rendered glossary line; matched the $Term|definition|chapters source line.
- Edit 2 (Should fix): applied-with-adjustment. Original was the rendered glossary lines, shown with a blank line between them; the source has consecutive lines, so matched those and swapped them.
- Edit 3 (Should fix): applied-with-adjustment. Original was the rendered glossary lines, shown with a blank line between them; the source has consecutive lines, so inserted the new entry between them in the source $Term|definition|chapters format.
- Edit 4 (Should fix): applied-with-adjustment. Original was the rendered glossary line; matched the source line.
- Edit 5 (Should fix): applied-with-adjustment. Original was the rendered glossary line; matched the source line.
- Edit 6 (Optional): applied-with-adjustment. Original was the rendered glossary line; matched the source line.

### Colophon — Edition record (c36)

- Edit 1 (Should fix): applied.
- Edit 2 (Should fix): applied.
- Edit 3 (Optional): applied.
