# r03 — Basic generics

30 December 2026, on the same Blood 0.0.25 baseline. This revision builds on [r02](r02-revision-footer.md).

- Expanded "A second kind of generality" in Chapter 6 (`text/06.md`), following the plan in `blood-generics-notes.md`. Added five paragraphs and listings 6.11 through 6.15. Listings 6.11 through 6.14 are the four proposed listings, copied verbatim. Listing 6.15 shows two constraints joined inline, `T: Ord + Copy`, using the function that Blood compiled for those notes. The prose also covers generic enums and the absence of a separate `where` clause for constraints. Existing listings 6.1 through 6.10 and their paragraphs are unchanged.
- Added glossary entries for Constraint, Generic and Parametric polymorphism to `text/35.md`, in alphabetical order.
- Added two rows to the notation appendix (`text/30.md`), for type parameters and for constraints on them.
- Set the cover revision to r03 in `build.py` and added the corresponding entry to the edition record (`text/36.md`).
- Wrapped the long final line of listing 6.11 visually in the HTML reader and the PDF (`build.py` and `tools/book.css`), keeping its source text verbatim.
- Updated the landing page (`index.html`) from 238 to 241 pages and regenerated verification data for all 130 Blood listings.
