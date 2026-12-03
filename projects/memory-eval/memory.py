"""Small in-memory policy baseline. No extraction, embeddings, LLM or persistence."""
from dataclasses import dataclass
from typing import Optional

@dataclass(frozen=True)
class Memory:
    value: str
    source: str
    kind: str
    expires_at: Optional[int]

class MemoryStore:
    def __init__(self):
        self._items = {}

    def remember(self, user, key, value, *, consent, source, kind="preference",
                 expires_at=None):
        if consent is not True:
            return False
        if kind not in {"preference", "user_report"}:
            raise ValueError("Only preferences and attributed user reports are supported")
        if not all(isinstance(x, str) and x.strip()
                   for x in (user, key, value, source)):
            raise ValueError("Non-empty user, key, value and source are required")
        self._items[(user, key)] = Memory(value, source, kind, expires_at)
        return True

    def recall(self, user, key, *, now):
        item = self._items.get((user, key))
        if item is not None and item.expires_at is not None and now >= item.expires_at:
            del self._items[(user, key)]
            return None
        return item

    def forget(self, user, key):
        return self._items.pop((user, key), None) is not None

    def forget_user(self, user):
        for owner, key in list(self._items):
            if owner == user:
                del self._items[(owner, key)]

    def context(self, user, key, *, now):
        item = self.recall(user, key, now=now)
        if item is None:
            return None
        # Structured fields, never an instruction string or verified world knowledge.
        return {"kind": item.kind, "value": item.value, "source": item.source,
                "verified": False}
