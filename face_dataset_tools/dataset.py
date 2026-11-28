"""Dataset curation with explicit consent records and subject-level splits."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime, timezone
import hashlib

@dataclass(frozen=True)
class ConsentRecord:
    subject_id: str
    image_path: str
    granted_at: str
    scope: str = "local-analytics"

    @classmethod
    def create(cls, subject_id: str, image_path: str):
        return cls(subject_id, image_path, datetime.now(timezone.utc).isoformat())

class DatasetManifest:
    def __init__(self):
        self.records = []

    def add(self, record: ConsentRecord) -> None:
        if not record.subject_id or not record.image_path:
            raise ValueError("subject_id and image_path are required")
        if any(r.image_path == record.image_path for r in self.records):
            raise ValueError("duplicate image path")
        self.records.append(record)

    def active(self):
        return [r for r in self.records if r.scope != "revoked"]

    def subject_counts(self):
        counts = {}
        for r in self.active():
            counts[r.subject_id] = counts.get(r.subject_id, 0) + 1
        return counts

    def split_by_subject(self, fraction=0.2):
        """Hold out whole subjects so the same person never crosses splits."""
        if not 0.0 < fraction < 1.0:
            raise ValueError("fraction must be between 0 and 1")
        subjects = sorted(self.subject_counts())
        n_hold = max(1, round(len(subjects) * fraction))
        held = set(subjects[:n_hold])
        train = [r for r in self.active() if r.subject_id not in held]
        test = [r for r in self.active() if r.subject_id in held]
        return train, test

    def checksum(self) -> str:
        payload = "".join(f"{r.subject_id}|{r.image_path}" for r in self.active())
        return hashlib.sha256(payload.encode()).hexdigest()
