# Workspace Taxonomy and Safe Archiving

## Purpose

Use this taxonomy to make a manuscript workspace easy to audit without breaking code paths, reference links, or provenance.

## Root-Level Assets That Stay in Place

Keep the executable research package at the repository root unless an explicit migration is approved and all relative paths are updated and tested:

- `01_Parametric_Simulation_Database_Construction.ipynb` through `04_EUI_OCEI_Coupling_and_Carbon_Analysis.ipynb`;
- `input/`, `data/`, `outputs_step1/` through `outputs_step4/`, and `tools/`;
- `AGENTS.md`, `README.md`, `README_中文版.md`, and repository metadata.

These are not clutter. They are fixed-path dependencies in the documented four-step reproduction route.

## Revision Folders

Use dated folders and keep a short index at the root.

| Folder role | Contents | Do not place here |
| --- | --- | --- |
| `第一轮修改流程文件/` | reviewer notes, analyses, editor drafts, intermediate manuscripts, early response drafts | a file submitted as the final first-round artifact |
| `第一轮修改最终版本/` | exact first-round manuscript and submitted attachments | exploratory drafts |
| `第二轮修改流程文件/` | second-round analyses, reviewer planning, intermediate revised manuscripts, scope drafts | the selected final second-round package |
| `第二轮修改最终版本/` | selected second-round manuscripts and reviewer responses | production-layout proofs |
| `生产校样与作者更名_YYYY-MM-DD/` | MDPI production DOCX, proof variants, author-fact corrections, generated proof PDFs | pre-production revision drafts |
| `论文最终版本YYYY-MM-DD/` | the exact upload-ready pair and its local PDF check | alternate candidate files |
| `归档_测试与临时文件/` | parser artifacts, test DOCX files, temporary extraction directories | active manuscript sources |

## Naming Rules

Use a readable project stem plus a purpose and ISO date:

`<title-or-manuscript-id>_<phase>_<YYYY-MM-DD>[_marked|_clean|_submission].docx`

Use the following meanings consistently:

- `clean`: accepted text with no author markings;
- `marked`: visible author revision markings for review;
- `proof`: production-supplied or production-derived proof;
- `submission`: exact intended upload file;
- `archive`: preserved history, never the active source.

Do not call two materially different documents `final`. Retain the publisher's original filename for the production-supplied file and create derivative names only for author work.

Within each revision folder, order subfolders by workflow stage: `01_原始材料`, `02_分析与修改方案`, `03_论文中间版本`, `04_回复信中间版本`, followed by final or archive folders where applicable. Keep an unmovable but clearly named historical result directory in place and record the exception in the root archive index instead of forcing a risky recursive move.

## Office Lock Files

Files matching `~$*.docx` are Word or WPS lock files. Do not move or delete them while an Office application might own the file. They are temporary and should disappear when the document closes. If one remains after all Office applications are closed, verify that it is not actively locked before removing it.

## Before and After Moving Files

1. List the source files and determine their phase and role.
2. Preserve source files during the move; do not use cleanup as a reason to delete ambiguous artifacts.
3. Confirm every moved path exists at its destination.
4. Confirm the root four notebooks and dependent data/output directories still exist.
5. Add or update the root archive index with active file paths and a short reason for any root-level exception.
