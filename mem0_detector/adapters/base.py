from abc import ABC, abstractmethod
from dataclasses import dataclass

@dataclass

class Rule:
    user_id: str
    text: str
    topic: str

class StorageAdapter(ABC):
    @abstractmethod
    def write_rule(self, rule: Rule) -> dict:
        ...