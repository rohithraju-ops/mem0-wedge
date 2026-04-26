import pytest
from mem0_detector import PatternDetector, CorrectionEvent, DetectorConfig
from mem0_detector.adapters import StorageAdapter, Rule


def test_public_api_importable():
    assert PatternDetector is not None
    assert CorrectionEvent is not None
    assert DetectorConfig is not None
    assert StorageAdapter is not None
    assert Rule is not None


def test_config_defaults():
    cfg = DetectorConfig()
    assert cfg.pattern_threshold == 3
    assert "haiku" in cfg.extraction_model.lower()


def test_abc_enforces_write_rule():
    class BadAdapter(StorageAdapter):
        pass

    with pytest.raises(TypeError):
        BadAdapter()


def test_threshold_behavior():
    class DummyAdapter(StorageAdapter):
        def write_rule(self, rule: Rule) -> dict:
            return {"status": "ok"}

    d = PatternDetector(adapter=DummyAdapter(), config=DetectorConfig(pattern_threshold=3))

    assert d.record("alice", "x=0.85", "x=config.T", "code_style") is None
    assert d.record("alice", "x=0.85", "x=config.T", "code_style") is None
    assert d.record("alice", "x=0.85", "x=config.T", "code_style") is not None