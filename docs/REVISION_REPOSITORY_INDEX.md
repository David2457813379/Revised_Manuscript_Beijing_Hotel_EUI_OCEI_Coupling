# Revision Repository Index

This index records the chronological role of the manuscript repositories accessible to the connected GitHub account on 19 July 2026. GitHub repositories cannot be placed inside folders, so the repositories are classified here by revision stage and canonical status.

## Chronological Research Sequence

| Order | Repository | Revision role | Status |
|---:|---|---|---|
| 1 | [paper-revision-second-version](https://github.com/David2457813379/paper-revision-second-version) | Early second code-package restructuring and four-notebook workflow draft | Historical snapshot |
| 2 | [paper-revision-2026-06-15](https://github.com/David2457813379/paper-revision-2026-06-15) | Initial reproducibility baseline dated 15 June 2026 | Historical snapshot |
| 3 | [paper-revision-6-16-V1](https://github.com/David2457813379/paper-revision-6-16-V1) | 16 June evidence and documentation enhancement | Historical snapshot |
| 4 | [2026-6-19](https://github.com/David2457813379/2026-6-19) | Reviewer-facing evidence expansion and validation tooling | Historical snapshot |
| 5 | [2026-6-20](https://github.com/David2457813379/2026-6-20) | 20 June refinement and validation checkpoint | Historical snapshot |
| 6 | [2026-6-21](https://github.com/David2457813379/2026-6-21) | Mature first-round reviewer-facing code and output package | Historical milestone |
| 7 | [Revised_Manuscript_Beijing_Hotel_EUI_OCEI_Coupling](https://github.com/David2457813379/Revised_Manuscript_Beijing_Hotel_EUI_OCEI_Coupling) | Consolidated reproducibility package aligned with the final manuscript | **Current canonical repository** |

## Non-Research Repositories

- [David2457813379](https://github.com/David2457813379/David2457813379) is the GitHub profile and repository index.
- [papar-revision](https://github.com/David2457813379/papar-revision) is an empty repository with a typographical name. It is not part of the evidence chain and is a candidate for manual archive or deletion after owner confirmation.

## Repository Policy

- Use the canonical repository for citations, reviewer access, and future reproducibility work.
- Keep historical repositories read-only whenever possible; do not mix later outputs into earlier snapshots.
- Add a short repository description or archived status to historical repositories if desired, but do not delete them until all unique commits and unpushed Codespace work have been checked.
- The reusable workflow skill is stored at [skills/mdpi-sustainable-manuscript-workflow](../skills/mdpi-sustainable-manuscript-workflow/SKILL.md).

## Codespaces Boundary

A GitHub Codespace is a disposable cloud development environment. Its expiry does **not** delete the GitHub repository. It can, however, delete uncommitted or unpushed files stored only inside that Codespace. Before allowing an expiring Codespace to be deleted, open it, inspect `git status`, commit and push required changes, or download a backup.