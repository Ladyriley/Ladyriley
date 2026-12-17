# Synthetic memory-policy run — 2026-12-18

AI-assisted verification of the existing reference implementation on Python 3.12.16 (Linux). The fetched source bytes were checked against the corresponding Git blob SHAs.

```sh
python3 projects/memory-eval/evaluate.py
```

**Observed result: 18/18 synthetic regression checks passed, process exit code 0.**

| Policy concern | Passing checks |
| --- | --- |
| Consent | Refusal; refused write not retained |
| Recall and corrections | Retrieve preference; explicit correction; correction isolated |
| User isolation | Other user isolated; forgetting isolated; user deletion isolated |
| Expiry | Before expiry; expiry boundary; expired record not resurrected |
| Forgetting | Existing key; missing key; forgotten record not recalled |
| Attribution | User report not verified; unsupported fact kind rejected |
| Whole-user deletion | First key deleted; second key deleted |

Source snapshot:
- `memory.py`: `d6ef0af5b48b0987005ccf5662a0e8e59e3ad7aa`
- `evaluate.py`: `5f5421a1ca33387043f47975f29fd62667257509`

This proves the specified behavior of a small in-memory implementation in these synthetic cases. It does not measure an AI model's responses, retrieval relevance, resistance to sycophancy, privacy guarantees, real-user outcomes or production readiness.
