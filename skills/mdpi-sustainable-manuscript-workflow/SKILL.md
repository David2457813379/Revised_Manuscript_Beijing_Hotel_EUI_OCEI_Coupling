---
name: mdpi-sustainable-manuscript-workflow
description: Manage a reproducible building-energy research workspace through manuscript drafting, reviewer revision, MDPI production proofing, and submission archiving. Use when working with EnergyPlus notebooks, evidence-linked manuscript claims, DOCX/PDF proof files, reviewer responses, author metadata, tracked changes, broken cross-references, UTF-8 or mojibake diagnostics, or final-submission checklists.
---

# MDPI Sustainable Manuscript Workflow

Use this skill to operate a research-manuscript workspace without breaking the reproducibility package or confusing manuscript versions.

## Operating Rules

1. Read the repository `AGENTS.md` and the current editor/reviewer instructions before editing.
2. Treat the four root notebooks, `data/`, `input/`, `outputs_step1/` through `outputs_step4/`, and `tools/` as an executable reproducibility package. Keep their root-relative paths unless the user explicitly authorizes a migration and documentation update.
3. Separate evidence, manuscript prose, response letters, production proofs, and temporary experiments. Never overwrite a submitted or production-supplied source file.
4. Preserve the distinction between a clean manuscript, an author-marked revision, and an MDPI production proof. They have different purposes and must not be silently substituted for one another.
5. Do not invent numerical results, software versions, author roles, funding, affiliations, biography details, or claims of sustainability impact. State a bounded inference when evidence is incomplete.

## Start With an Evidence Map

For a manuscript change, record this five-part chain before writing prose:

- Concern: reviewer or editor request.
- Method: notebook, diagnostic, calculation, or document action.
- Evidence: exact output path and value.
- Interpretation: what the evidence supports.
- Boundary: what it does not prove.

Read `references/full-workflow-analysis.md` for the project-specific research and revision history. Read `references/workspace-taxonomy.md` before moving files.

## Workflow Gates

### Gate 0: Inventory and File Control

1. Inventory files by phase, extension, timestamp, and role before moving anything.
2. Keep executable research assets at their documented paths.
3. Put first- and second-round process drafts in separate process folders; put only final submission artifacts in final folders; keep production proofs in their own dated folder.
4. Do not move Office lock files (`~$*.docx`) while Word or WPS may be open. They disappear after the owning program closes.
5. Create an index file whenever a reorganization leaves root-level code in place for reproducibility reasons.

### Gate 1: Reproducibility and Evidence

Follow the notebook order:

1. `01_Parametric_Simulation_Database_Construction.ipynb`
2. `02_SRC_Sensitivity_and_Variable_Selection.ipynb`
3. `03_ML_Model_Training_and_Evaluation.ipynb`
4. `04_EUI_OCEI_Coupling_and_Carbon_Analysis.ipynb`

For code, notebook, README, or output edits, run the local validation required by `AGENTS.md`. Prefer isolated checks through `tools/validate_notebooks.py` when available. Start Notebook 01 with debug mode and `CONFIG["run_energyplus"] = False`; run a full EnergyPlus workflow only when the requested evidence genuinely requires regenerated simulations.

Report exact checks, regenerated outputs, and whether full EnergyPlus ran.

### Gate 2: Manuscript and Response Revision

1. Extract and inspect the whole manuscript before changing isolated sentences.
2. Align every new claim with an output, table, figure, or clearly stated limitation.
3. Keep terminology stable: `surrogate modeling`, `operational carbon`, `EnergyPlus-based surrogate`, and explicit EUI/OCEI boundaries.
4. Check figure/table/caption numbering, units, formula rendering, citation fields, references, and prose consistency together.
5. For a marked author copy, use the mode requested by the journal: Word Track Changes, visible color marking, or a separate response list. Do not treat yellow highlight as a substitute for Track Changes when the journal explicitly requests Word revisions.
6. Draft response letters point by point: quote the concern, state the action, identify the revised location, cite evidence, and retain a limitation where appropriate.

### Gate 3: MDPI Production Proof

1. Work from the production-supplied DOCX, not an earlier manuscript template.
2. Preserve production layout, references, comments, and author metadata unless the proof request explicitly requires a correction.
3. Use Microsoft Word built-in Track Changes for author corrections. WPS may display Word revisions differently; verify the deliverable in Word before upload.
4. Check author names, order, affiliations, emails, corresponding author, funding, conflicts, author contributions, data availability, figures, and tables with the authors. These are factual confirmations, not editorial guesses.
5. Resolve broken `REF` fields into stable citation text before delivery; verify that no `Error! Reference source not found.` string remains.
6. Keep native Office Math objects as equations. Do not convert them to text boxes or tables.
7. Export a PDF only as a local visual check unless the editorial system specifically requests it. Upload the tracked DOCX when that is the requested artifact.

Read `references/production-proof-and-encoding.md` before modifying a proof.

## Encoding and Tool Discipline

All source Markdown, Python, JSON, CSV, and notebook text should be UTF-8. A garbled terminal display does not prove the source file is corrupt.

- Decode source text as `utf-8-sig` before considering a repair.
- Do not rewrite a file merely because PowerShell, a pipe, or a tool call renders Chinese as `????` or mojibake.
- Avoid passing Chinese paths through an ASCII-encoded `python -` pipeline. Prefer relative paths, a UTF-8 script saved to disk, or an ASCII temporary path.
- Treat DOCX as a ZIP/OOXML package, not a UTF-8 text file. Use Word COM for visible tracked edits; use targeted OOXML only when Word automation is unsafe and validate the result in Word.
- Use `scripts/utf8_mojibake_audit.py` before bulk text work. Use `scripts/docx_proof_audit.py` after DOCX edits.

## Delivery Checklist

Before delivery, confirm:

- source, clean, marked, proof, and submission files are distinct and named by phase/date;
- reviewer/editor requests are mapped to visible manuscript changes or a response document;
- DOCX contains the required comments and revision mode;
- author facts are confirmed by the authors;
- no broken reference text, duplicate captions, malformed units, title artifacts, or accidental track-change residue remains;
- DOCX/PDF structure was checked, and PDF pages were rendered when the renderer is available;
- final report states what was checked and what was not run.

## Resources

- `references/full-workflow-analysis.md`: detailed research, manuscript, revision, and failure analysis.
- `references/workspace-taxonomy.md`: safe folder taxonomy and migration rules.
- `references/production-proof-and-encoding.md`: Word/WPS/MDPI proof and UTF-8 safeguards.
- `scripts/utf8_mojibake_audit.py`: read-only UTF-8 and suspicious-character scan.
- `scripts/docx_proof_audit.py`: read-only DOCX structural audit.
