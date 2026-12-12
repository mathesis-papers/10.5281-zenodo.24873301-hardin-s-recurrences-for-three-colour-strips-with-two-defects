# Hardin's recurrences for three-colour strips with two defects

Build the article with `tectonic note.tex` (Tectonic 0.17.0), or run
`pdflatex note.tex` twice. The bibliography is included in `note.tex`.

Run `python3 verify.py` using Python 3. The calculations check exact integer
transfer identities for widths three through seven and for heights two and
three, their preceding residuals, and reduced generating-function denominator
degrees for widths three through seven. The written proofs explain how the
finite identities imply the full recurrence ranges and give the path counts.

`HardinA229691Strip.result` proves the width-five recurrence from height eight,
and `HardinA229692Strip.result` proves the width-six recurrence from height
twelve. The pinned Lean sources are linked in the article's proof scope.

Haobo Ma and Wenlin Zhang. Licensed under CC BY 4.0.
