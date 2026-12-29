# Building the source PDFs

The two PDF documents are independent, with their own title pages and pagination. The main paper is 36 pages and the Technical Companion is 39 pages. Source text is included in source_main/ and source_companion/ respectively; each uses standard LaTeX packages. On a working TeX Live installation:

    cd paper/source_main
    pdflatex -interaction=nonstopmode -halt-on-error one-point-changes-the-network.tex
    pdflatex -interaction=nonstopmode -halt-on-error one-point-changes-the-network.tex
    cd ../source_companion
    pdflatex -interaction=nonstopmode -halt-on-error equal-score-league-enumeration.tex
    pdflatex -interaction=nonstopmode -halt-on-error equal-score-league-enumeration.tex

The included PDFs were compiled with pdfTeX 1.40.26, TeX Live 2025/dev Debian and LaTeX2e 2024-11-01 patch 2. In the cloud, the distribution-wide font/format databases were absent, so a writable TeX format and standard installed AMS font maps were initialized; this does not modify the source. Different TeX installations or timestamps can change bytes or pagination. The shipped PDFs were visually checked and are the authoritative release artifacts. For historic relative script examples in the technical companion, use the evidence/v4/ directory and the current evidence/README.md paths, not the source folder.
