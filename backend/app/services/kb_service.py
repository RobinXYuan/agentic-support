import json
import os
import uuid
from pathlib import Path
from typing import Optional

import jieba

from app.config import KB_DIR
from app.models.admin import KBItem


class KBService:
    def __init__(self, kb_dir: str | None = None):
        self.kb_dir = Path(kb_dir or KB_DIR)
        self.kb_dir.mkdir(parents=True, exist_ok=True)

    def _file_path(self, filename: str = "faq.json") -> Path:
        return self.kb_dir / filename

    def load_entries(self, filename: str = "faq.json") -> list[KBItem]:
        path = self._file_path(filename)
        if not path.exists():
            return []
        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
        except (json.JSONDecodeError, IOError):
            return []
        return [KBItem(**item) for item in data]

    def _save_entries(self, entries: list[KBItem], filename: str = "faq.json") -> None:
        path = self._file_path(filename)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(
                [entry.model_dump() for entry in entries],
                f,
                ensure_ascii=False,
                indent=2,
            )

    def search(self, query: str, top_k: int = 3) -> list[KBItem]:
        entries = self.load_entries()
        if not entries or not query.strip():
            return []

        keywords = set(jieba.lcut(query.lower()))

        scored: list[tuple[KBItem, float]] = []
        for entry in entries:
            title_words = set(jieba.lcut(entry.title.lower()))
            content_words = set(jieba.lcut(entry.content.lower()))
            tag_words = set(t.lower() for t in entry.tags)

            score = (
                len(keywords & title_words) * 3
                + len(keywords & content_words) * 1
                + len(keywords & tag_words) * 2
            )

            if score > 0:
                scored.append((entry, score))

        scored.sort(key=lambda x: x[1], reverse=True)
        return [item for item, _ in scored[:top_k]]

    def get_entry(self, entry_id: str) -> Optional[KBItem]:
        entries = self.load_entries()
        for entry in entries:
            if entry.id == entry_id:
                return entry
        return None

    def create_entry(self, entry: KBItem) -> KBItem:
        if not entry.id:
            entry.id = str(uuid.uuid4())
        entries = self.load_entries()
        entries.append(entry)
        self._save_entries(entries)
        return entry

    def update_entry(self, entry_id: str, updated: KBItem) -> Optional[KBItem]:
        entries = self.load_entries()
        for i, entry in enumerate(entries):
            if entry.id == entry_id:
                updated.id = entry_id
                entries[i] = updated
                self._save_entries(entries)
                return updated
        return None

    def delete_entry(self, entry_id: str) -> bool:
        entries = self.load_entries()
        original_len = len(entries)
        entries = [e for e in entries if e.id != entry_id]
        if len(entries) < original_len:
            self._save_entries(entries)
            return True
        return False
