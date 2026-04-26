from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from typing import TYPE_CHECKING

from .config import DetectorConfig

if TYPE_CHECKING:
    from .adapters.base import StorageAdapter 

@dataclass

class CorrectionEvent:
    user_id: str 
    agent_output: str 
    user_correction: str 
    topic:  str = "general"

class PatternDetector:
    def __init__(
        self,
        adapter: "StorageAdapter",
        config: DetectorConfig | None = None,
    ) -> None:
        self.adapter = adapter
        self.config = config or DetectorConfig()
        self._events: dict = defaultdict(lambda: defaultdict(list))
    
    def record(
        self,
        user_id: str,
        agent_output: str,
        user_correction: str,
        topic: str = "general",
    ) -> dict | None:

        event = CorrectionEvent(
            user_id = user_id,
            agent_output = agent_output,
            user_correction = user_correction,
            topic = topic,
        )

        self._events[user_id][topic].append(event)

        if self._pattern_detected(user_id, topic):
            return self._extract_and_write(user_id, topic)
        
        return None

    def _pattern_detected(
        self,
        user_id: str,
        topic:  str,
    ) -> bool:
        return  len(self._events[user_id][topic]) >= self.config.pattern_threshold

    def _extract_and_write(
        self,
        user_id: str,
        topic: str,
    ) -> dict:
            # Tuesday: replace with real extractor call
        print(f"[PatternDetector] Pattern detected — user='{user_id}' topic='{topic}'")
        return {"status": "STUB — extraction not yet wired"}
    
    def get_event_count(
        self,
        user_id: str,
        topic: str
    ) -> int:
        return len(self._events[user_id][topic])