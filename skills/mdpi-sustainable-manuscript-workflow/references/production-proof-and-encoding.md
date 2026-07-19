# Production Proof and Encoding Discipline

## Production Proof Contract

Work from the publisher-supplied DOCX. Keep that original unchanged and make only factual corrections required by the production editor.

1. Read the proof email for upload format, deadline, and requested marking method.
2. Preserve production layout and copyediting unless a correction is required.
3. Confirm author names, order, affiliations, emails, funding, conflicts, and data availability with the authors.
4. Use Microsoft Word Track Changes when explicitly requested; highlight and colored text are not substitutes.

## Word, WPS, and OOXML

- Microsoft Word is authoritative for final proof display, tracked revisions, field updates, and equations.
- WPS can display balloons, comments, fields, styles, and equations differently. Check a suspected rendering problem in Word before altering the source.
- DOCX is an OOXML ZIP package, not a UTF-8 text file. Use structural inspection only for targeted checks, then reopen the result in Word.
- Preserve native Office Math objects as equations. Do not turn them into text boxes or tables.
- Search the final proof for `Error! Reference source not found.` and resolve genuinely broken references into stable citation text or valid fields.

## Encoding Discipline

For source text files, use UTF-8. Prefer `utf-8-sig` when reading Windows-authored Markdown, CSV, JSON, Python, and notebook text because it tolerates an optional byte-order mark.

| Symptom | Likely cause | Response |
| --- | --- | --- |
| Chinese becomes `????` only in a terminal | console or pipe code page | reopen as UTF-8; do not rewrite the source |
| Text becomes mojibake or replacement characters after conversion | wrong decode/encode operation | inspect original bytes before repair |
| Python receives a Chinese absolute path as question marks | shell handoff limitation | use a relative path, UTF-8 script file, or ASCII temporary path |
| DOCX differs between office suites | renderer/font difference | validate in Word and inspect OOXML |

Use the read-only encoding audit before bulk text work. A detection result is evidence to inspect, not authorization to rewrite files automatically.
