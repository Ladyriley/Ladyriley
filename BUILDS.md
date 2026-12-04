# Builds & Interaction

A practical capability map: what exists, how to inspect it, and what still needs validation. All work is AI-assisted; implementation evidence and limitations are kept alongside the artifacts.

| Capability | Project | Inspect or try | Evidence & status |
| --- | --- | --- | --- |
| Web development | An Archive of Becoming | [Live website](https://ladyriley.github.io/riley-archive-of-becoming/) · [Source](https://github.com/Ladyriley/riley-archive-of-becoming) | Static bilingual site, filters, search and case-study navigation. |
| Interactive browser experience | Midnight Bookshop | [Open game](https://ladyriley.github.io/riley-archive-of-becoming/experiences/bookshop/) · [Build files](https://github.com/Ladyriley/riley-archive-of-becoming/tree/main/experiences/bookshop) | Browser prototype; shipped build assets, not a complete development-source repository. |
| Local App & structured data | RILIUM Cast | [Source & run instructions](https://github.com/Ladyriley/rilium-cast) · [Example output](https://github.com/Ladyriley/rilium-cast/blob/main/demo/casting-book.html) | Stable v0.1.1: actor editing, autosave, JSON validation/backup, script evidence, prompts and HTML export. 12 Python tests and UI state checks passed on this snapshot. Image adapter disabled in this release. |
| Computer vision & HCI | Tabletop Piano | [Source & scope](https://github.com/Ladyriley/tabletop-piano) | Existing hand-motion piano prototype. 17 deterministic mapping checks passed; no fresh camera/audio test. Not verified tabletop contact or optical projection. |
| Local AI integration | RILIUM AIGC Studio | [Engineering case](PROJECTS.md#rilium-aigc-studio) | Local macOS workstation with recorded image, short-shot, speech and assembly experiments. Not a cloud service or commercial-quality release. |
| AI memory policy | Memory & Evaluation | [Runnable code](projects/memory-eval) | Consent, correction, expiry, deletion, attribution and user isolation. 18 synthetic regression checks; no model-performance claim. |
| Research methodology | Evidence into Decisions | [Public case study](https://ladyriley.github.io/riley-archive-of-becoming/projects/research.html) | Sources, unknown conditions and human review. Local research prototype described; no measured impact claimed. |
| AI ethics | Sycophancy & Epistemic Responsibility | [Protocol](PROJECTS.md#ai-ethics--sycophancy) | Paired evaluation design and rubric. No empirical model-comparison results. |
| Education & creative research | Admission Is Not Access | [Research outline](PROJECTS.md#admission-is-not-access) | Ongoing independent project; artist-book concept distinguished from a completed edition. |

## Tabletop Piano: interaction contract

The published prototype follows camera input → hand landmarks → fingertip-motion heuristic → note mapping → synthesized sound and visual feedback. This demonstrates an interaction pipeline, not physical contact detection. The next validation gate requires a suitable external camera view, calibrated surface coordinates and ground-truth tap labels. Record false activations, missed taps, latency and multi-finger behavior before claiming tabletop performance. No new hardware has been purchased.

## RILIUM Cast: reproducible App workflow

The stable release runs locally with Python's standard library. Start the server, analyze the included original fictional script, edit an actor, compare identity text against the baseline, generate prompts and export a Casting Book. Browser drafts and portable JSON backups provide distinct recovery mechanisms. No API keys or paid calls are needed for this snapshot. Newer visual-casting work is separate and is not represented as part of v0.1.1.

## Evidence standard

A live website, runnable local app, source snapshot, research protocol and concept are different deliverables. Verification checks establish only the behavior they exercise. A successful technical export is not an evaluation of artistic quality, commercial readiness or user impact. No private application records or camera recordings are included.
