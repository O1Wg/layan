from pathlib import Path
import tomllib

def test_contract_and_boundaries():
    root = Path(__file__).parents[1]
    data = tomllib.loads((root / "agent.toml").read_text(encoding="utf-8"))["agent"]
    personality = (root / "personality.md").read_text(encoding="utf-8").lower()
    assert (data["interface_version"], data["id"]) == ("1.0", "layan")
    assert "never use guilt" in personality and "accepts a no" in personality

