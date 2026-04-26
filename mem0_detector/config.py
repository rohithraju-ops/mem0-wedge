import os 
from dataclasses import dataclass, field 

@dataclass
class DetectorConfig:
    pattern_threshold: int = 3
    extraction_model: str = "claude-haiku-20240307"
    mem0_api_key: str = field(default_factory = lambda: os.getenv("MEM0_API_KEY", ""))
    anthropic_api_key: str = field(default_factory = lambda: os.getenv("ANTHROPIC_API_KEY", ""))
