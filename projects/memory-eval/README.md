# Personal AI / Memory & Evaluation

**Experimental · Python 3.9+ · standard library only · synthetic data**

A deliberately small reference implementation for a product question: **what should a personal AI be allowed to remember and reuse?**

This is a newly created, AI-assisted portfolio experiment. It does not call a model, extract memories from conversations, implement semantic retrieval or demonstrate production readiness.

**Verified 2026-12-18:** 18/18 synthetic regression checks passed. [Run record with source hashes](verification-2026-12-18.md). This is a policy implementation check, not a model benchmark.

## Run

From the repository root:

```sh
python3 projects/memory-eval/evaluate.py
```

The command prints a JSON report and exits nonzero if a check fails. [memory.py](memory.py) implements the baseline; [evaluate.py](evaluate.py) contains the scenarios.

## Policy choices

| Concern | Implemented behavior | Boundary |
| --- | --- | --- |
| Consent | Writes require an explicit Boolean consent signal | The caller supplies it; no consent UI |
| Correction | A new accepted write replaces the same user's key | Last write wins; no conflict inference or audit log |
| Expiry | A record expires at the supplied time boundary | Caller-supplied integer time; lazy removal on access |
| Forgetting | Delete a key or all records for one user | In-memory records only; no backups or derived indexes |
| Isolation | Records are keyed by user and memory key | Caller-supplied user ID; not authentication |
| Epistemic status | A preference or user report retains its source and is marked unverified | A downstream model could still misuse it |

## Evaluation design

The synthetic checks cover consent refusal, retrieval, isolation, explicit corrections, expiration, deletion and attribution of user reports. They are regression checks of this policy baseline, not an independent evaluation of an AI model.

A passing check for an unverified user report **does not establish resistance to sycophancy**. That would require a separate response-generation task, scoring rubric and adversarial cases. Likewise, structured context alone does not prevent prompt injection.

## Next experiments

- Test retrieval relevance and stale memories against distractors.
- Add ambiguous corrections and mutually inconsistent reports.
- Evaluate whether generated answers distinguish preferences from evidence.
- Measure deletion propagation once persistence or search indexes exist.

## Limits

No encryption, identity verification, persistence, concurrency control, semantic search or LLM integration. Do not store real personal information in this demonstration. All included scenarios are invented.
