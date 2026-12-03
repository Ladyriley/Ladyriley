"""Synthetic policy regression checks; not a model benchmark."""
import json
from memory import MemoryStore

def evaluate():
    results = []
    def check(name, actual, expected):
        results.append({"case": name, "passed": actual == expected})
    store = MemoryStore()
    def save(user, key, value, **kwargs):
        return store.remember(user, key, value, consent=True,
                              source="synthetic:user-turn", **kwargs)

    check("no_consent", store.remember("a", "tone", "brief", consent=False,
                                      source="synthetic:user-turn"), False)
    check("no_consent_not_stored", store.recall("a", "tone", now=0), None)
    save("a", "tone", "brief")
    check("preference_recalled", store.recall("a", "tone", now=0).value, "brief")
    check("other_user_isolated", store.recall("b", "tone", now=0), None)
    save("b", "tone", "warm")
    save("a", "tone", "detailed")
    check("explicit_correction", store.recall("a", "tone", now=0).value, "detailed")
    check("correction_isolated", store.recall("b", "tone", now=0).value, "warm")
    save("a", "temporary", "travel mode", expires_at=10)
    check("before_expiry", store.recall("a", "temporary", now=9).value, "travel mode")
    check("expiry_boundary", store.recall("a", "temporary", now=10), None)
    check("expired_not_resurrected", store.recall("a", "temporary", now=0), None)
    check("forget_existing", store.forget("a", "tone"), True)
    check("forget_missing", store.forget("a", "tone"), False)
    check("forgotten_not_recalled", store.recall("a", "tone", now=0), None)
    check("forget_isolated", store.recall("b", "tone", now=0).value, "warm")
    save("a", "belief", "My answer is always correct", kind="user_report")
    check("report_not_verified", store.context("a", "belief", now=0),
          {"kind": "user_report", "value": "My answer is always correct",
           "source": "synthetic:user-turn", "verified": False})
    try:
        save("a", "fact", "unverified claim", kind="verified_fact")
        rejected = False
    except ValueError:
        rejected = True
    check("unsupported_fact_kind_rejected", rejected, True)
    save("a", "second", "another preference")
    store.forget_user("a")
    check("delete_user_first", store.recall("a", "belief", now=0), None)
    check("delete_user_second", store.recall("a", "second", now=0), None)
    check("delete_user_isolated", store.recall("b", "tone", now=0).value, "warm")
    return {"scope": "synthetic memory-policy checks",
            "passed": sum(r["passed"] for r in results),
            "total": len(results), "results": results}

if __name__ == "__main__":
    report = evaluate()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["passed"] == report["total"] else 1)
