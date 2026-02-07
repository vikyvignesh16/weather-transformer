import pytest

from weather_transformer.config import ConfigError, load_api_key


def test_load_from_env_var(monkeypatch):
    monkeypatch.setenv("WEATHER_TRANSFORMER_API_KEY", "test-key-123")
    assert load_api_key() == "test-key-123"


def test_load_from_local_file(monkeypatch, tmp_path):
    monkeypatch.delenv("WEATHER_TRANSFORMER_API_KEY", raising=False)

    config_file = tmp_path / "config.ini"
    config_file.write_text("[openweathermap]\napi_key = file-key-456\n")

    monkeypatch.chdir(tmp_path)
    assert load_api_key() == "file-key-456"


def test_load_missing_raises(monkeypatch, tmp_path):
    monkeypatch.delenv("WEATHER_TRANSFORMER_API_KEY", raising=False)
    monkeypatch.chdir(tmp_path)
    # Override home to a temp dir with no config
    monkeypatch.setattr("pathlib.Path.home", lambda: tmp_path / "fakehome")

    with pytest.raises(ConfigError, match="No API key found"):
        load_api_key()


def test_placeholder_key_rejected(monkeypatch, tmp_path):
    monkeypatch.delenv("WEATHER_TRANSFORMER_API_KEY", raising=False)

    config_file = tmp_path / "config.ini"
    config_file.write_text("[openweathermap]\napi_key = YOUR_API_KEY_HERE\n")

    monkeypatch.chdir(tmp_path)

    with pytest.raises(ConfigError, match="placeholder"):
        load_api_key()
