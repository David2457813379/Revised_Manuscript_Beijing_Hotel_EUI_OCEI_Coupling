# Reusable Manuscript Workflow Skill

This directory contains a reusable Codex skill distilled from the complete revision, reproducibility, reviewer-response, production-proof, and archival workflow used for the Beijing hotel EUI-OCEI manuscript.

## Available Skill

- [mdpi-sustainable-manuscript-workflow](./mdpi-sustainable-manuscript-workflow/SKILL.md)

The skill coordinates manuscript revision, code-evidence alignment, reviewer responses, DOCX/PDF proofing, UTF-8 and mojibake checks, repository organization, and final-delivery controls.

## Typical Use

Invoke the skill when a task involves one or more of the following:

- revising an MDPI or similar journal manuscript;
- mapping reviewer comments to code, data, figures, tables, and manuscript text;
- producing clean and visibly marked revision files;
- auditing equations, citations, cross-references, figures, tables, and terminology;
- checking production proofs without reverting publisher formatting;
- organizing revision rounds and preserving final submission artifacts;
- preventing UTF-8, mojibake, and Word-field corruption.

## Package Structure

- `SKILL.md`: entrypoint, trigger conditions, workflow, and delivery rules.
- `agents/openai.yaml`: skill metadata and invocation guidance.
- `references/full-workflow-analysis.md`: end-to-end research and revision playbook.
- `references/production-proof-and-encoding.md`: production-proof, Word-field, PDF, and encoding controls.
- `references/workspace-taxonomy.md`: file classification and archival taxonomy.
- `scripts/docx_proof_audit.py`: read-only DOCX structural audit.
- `scripts/utf8_mojibake_audit.py`: read-only UTF-8 and mojibake audit.

## Installation

Copy the complete `mdpi-sustainable-manuscript-workflow` directory into a Codex skill root, then restart or refresh the Codex session so that `SKILL.md` is discovered.

## Safety Boundaries

The included audit scripts are read-only. They do not accept tracked changes, overwrite manuscripts, execute EnergyPlus, or alter research outputs. Methodological changes must remain synchronized across notebooks, data, figures, manuscript claims, and response letters.

## Validation

Before publication, the local skill package passed:

- skill structure validation;
- UTF-8 and mojibake scanning;
- read-only DOCX proof-audit execution;
- verification that scripts did not create large intermediate artifacts.