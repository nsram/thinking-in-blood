# Thinking in Blood

*Programming, Computation, and the Ideas Behind Them*

An independent illustrated introduction to programming with Blood, from first expressions to effects, concurrency, verification and eight guided puzzles.

[Home](index.html) · [Read the book](Thinking-in-Blood.html) · [PDF](Thinking-in-Blood.pdf) · [Live notebook](https://nsram.github.io/blood-notebook/) · [Second Look](https://nsram.github.io/blood-notebook/second-look/)

## First review edition

The 29 December 2026 edition uses Blood 0.0.25, a pre-alpha release. The book will be updated at least monthly. The edition record is in the manuscript. No remote update or compiler installation happens when someone opens a copy.

The HTML and PDF work independently offline. The companion links open the separate interactive course. The book includes no compiler, WebAssembly bundle, third-party scripts or tracking. 
## GitHub Pages

Place the contents of this directory at the repository root. The three publication files are `index.html` (the landing page), `Thinking-in-Blood.html` (the reader) and `Thinking-in-Blood.pdf` (the print edition). Keep them side by side with these exact names. All three work under a GitHub Pages project path and locally.

In Settings → Pages, choose Deploy from a branch, select the branch containing the files and choose /(root). Save the setting. The intended site is [Thinking in Blood](https://nsram.github.io/thinking-in-blood/).

The landing page is maintained separately. Neither build command overwrites it. When changing the compiler baseline, edition label or pagination, update the corresponding text in index.html.

## Build

Python 3.10 or later can rebuild the HTML from the text files and verification record using only the standard library. Run these commands from the repository root.

    python build.py
    python tools/check_models.py

To regenerate both formats with resolved print page numbers, install the optional print dependencies, then run the print builder. It renders the same HTML twice and adds page furniture and PDF bookmarks. The standalone HTML builder leaves the print-only page number fields blank.

    python -m pip install -r requirements.txt
    python -m playwright install chromium
    python print_book.py
    python tools/audit.py

A CHROMIUM environment variable can specify a local Chromium executable. Page breaks vary with fonts and browser versions. The reference build uses Lora, DM Sans and DejaVu Sans Mono with system fallbacks. The website requires no font download.

## Check the examples

Use Node 24.11 or later and the notebook's pinned @sigmasd/blood-wasm 0.0.25. The verifier looks for a sibling checkout of blood-notebook. For another location, set BLOOD_WASM to the absolute path to the package's dist/direct.js file. Alternatively install that exact package locally outside the files you publish. A local node_modules directory is ignored by Git.

    node tools/verify.mjs
    python tools/check_models.py
    python print_book.py
    python tools/audit.py

The verifier resets the prompt between chapters. A Blood block may contain several inputs separated by a line containing two percent signs. The test report records the hash and final result of each block and flags unexpected errors. Building a modified example without updating verification.json fails. The two complete Blood files receive a whole-program check. The deliberate rejections and failed assertions must produce the expected diagnostic. Shell and Lean excerpts are instructional and excluded from the WebAssembly checks. These checks do not test native scheduling, execution time or optional packages.

## Editing

Files 01 through 27 in text/ are the chapters. File 00 is the preface. File 28 is the epilogue, files 29 through 34 are the six appendices and files 35 and 36 contain the index and edition record. Part introductions live in build.py. Diagrams are authored as vector drawings in tools/figures.py. The visual styles live in tools/book.css.

The manuscript is a small Markdown dialect. One blank line separates paragraphs. Tildes enclose inline code. Double hashes introduce section headings. A line beginning with an at-sign followed by a drawing name, vertical bar and caption requests an illustration. A block headed by an exclamation mark starts a listing. See the existing chapters for value, test, program, error, fail, shell and lean variants. A new listing ends at the next blank line.

Review each changed section in context. Read the chapter opening, worked examples and closing question together. Follow every dependency back to its first explanation. Revisit the surrounding part and check what the next part assumes. Finish by comparing both renderings and updating the edition record. Preserve each earlier release before switching compiler versions.

## Credit

This book extends the Blood Notebook and Second Look course materials. Kit Langton and the Anomaly team develop Blood. The examples were checked using sigmaSd's WebAssembly port. The historical atlas and annotated readings link to further sources. This is an independent learning project.
