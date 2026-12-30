# r02 — Revision footer

30 December 2026, on the same Blood 0.0.25 baseline. This revision builds on [r01](r01-editorial-review.md).

- Added the footer line "Revision r02 · 30 December 2026" to the foot of the cover in both the HTML reader and the PDF. It is generated from `REVISION` and `REVISION_DATE` in `build.py`.
- Reordered the edition record in `text/36.md` so that the 29 December 2026 first review edition and the 30 December 2026 editorial review each have their own paragraph below their heading, oldest first. The later entry is labelled "Revision r02".
- Added a tab icon to the HTML reader: `build.py` now writes the same inline SVG `<link rel="icon">` as the landing page (`index.html`) into the reader's `<head>`. The landing page itself is unchanged.
- Moved the code listing gutter rule closer to the line numbers, leaving about 0.8em of unshaded space between the rule and the code on screen and in print. Wrapped continuation lines stay aligned with the code.
- Showed the brackets explicitly in listing 1.1 (Chapter 1): `7 * 12 - 2` is now `(7 * 12) - 2`. Its value remains 82, and verification.json was updated for the new listing. This matches the surrounding prose, which introduces round brackets and then moves them in listing 1.2.
- Rewrote the explanation of the `u64` suffix before listing 1.3 in Chapter 1: Blood gives a bare whole number no default type, the program needs the `u64` clue both in a source file and in the notebook, and Chapter 2 introduces the number types and their suffixes. Removed the earlier clause about the prompt evaluating the shorter expression. Listing 1.3 itself is unchanged. The glossary has no separate suffix entry, so no index reference needed changing.
- Changed the opening paragraph of Chapter 1 from "A volunteer at the door wants a number for the sign outside." to "A volunteer at the door wants the number of seats for the sign outside."
