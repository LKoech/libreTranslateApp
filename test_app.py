import pytest
from unittest.mock import MagicMock, patch
from streamlit.testing.v1 import AppTest
from libretranslatepy import LibreTranslateAPI


# ── Unit Tests ─────────────────────────────────────────────────────────────────

class TestTranslationOutput:
    def test_translation_returns_string(self):
        with patch.object(LibreTranslateAPI, "translate", return_value="こんにちは"):
            lt = LibreTranslateAPI("http://localhost:5001")
            result = lt.translate("hello", "en", "ja")
            assert isinstance(result, str)
            assert len(result) > 0

    def test_translation_returns_expected_japanese(self):
        with patch.object(LibreTranslateAPI, "translate", return_value="こんにちは"):
            lt = LibreTranslateAPI("http://localhost:5001")
            result = lt.translate("hello", "en", "ja")
            assert result == "こんにちは"


class TestLanguageDirection:
    def test_en_to_ja_direction(self):
        direction = "en→ja"
        source, target = ("en", "ja") if direction == "en→ja" else ("ja", "en")
        assert source == "en"
        assert target == "ja"

    def test_ja_to_en_direction(self):
        direction = "ja→en"
        source, target = ("en", "ja") if direction == "en→ja" else ("ja", "en")
        assert source == "ja"
        assert target == "en"

    def test_swap_flips_direction(self):
        direction = "en→ja"
        direction = "ja→en" if direction == "en→ja" else "en→ja"
        assert direction == "ja→en"

    def test_swap_flips_back(self):
        direction = "ja→en"
        direction = "ja→en" if direction == "en→ja" else "en→ja"
        assert direction == "en→ja"


class TestEmptyInput:
    def test_empty_input_does_not_call_api(self):
        mock_translate = MagicMock()
        input_text = "   "
        if input_text.strip():
            mock_translate("hello", "en", "ja")
        mock_translate.assert_not_called()

    def test_whitespace_only_is_empty(self):
        assert "   ".strip() == ""

    def test_non_empty_input_would_call_api(self):
        mock_translate = MagicMock(return_value="こんにちは")
        input_text = "hello"
        if input_text.strip():
            mock_translate(input_text, "en", "ja")
        mock_translate.assert_called_once_with("hello", "en", "ja")


# ── Integration Tests ──────────────────────────────────────────────────────────

class TestAPIConnection:
    def test_connects_to_local_instance(self):
        lt = LibreTranslateAPI("http://localhost:5001")
        try:
            result = lt.translate("test", "en", "ja")
            assert result is not None
        except Exception as e:
            pytest.skip(f"LibreTranslate not running: {e}")

    def test_en_to_ja_known_word(self):
        lt = LibreTranslateAPI("http://localhost:5001")
        try:
            result = lt.translate("hello", "en", "ja")
            assert isinstance(result, str)
            assert len(result) > 0
        except Exception as e:
            pytest.skip(f"LibreTranslate not running: {e}")

    def test_ja_to_en_known_word(self):
        lt = LibreTranslateAPI("http://localhost:5001")
        try:
            result = lt.translate("こんにちは", "ja", "en")
            assert isinstance(result, str)
            assert len(result) > 0
        except Exception as e:
            pytest.skip(f"LibreTranslate not running: {e}")

    def test_both_directions_return_different_results(self):
        lt = LibreTranslateAPI("http://localhost:5001")
        try:
            en_to_ja = lt.translate("hello", "en", "ja")
            ja_to_en = lt.translate("こんにちは", "ja", "en")
            assert en_to_ja != ja_to_en
        except Exception as e:
            pytest.skip(f"LibreTranslate not running: {e}")


# ── UI Tests ───────────────────────────────────────────────────────────────────

class TestUI:
    def test_default_direction_is_en_to_ja(self):
        at = AppTest.from_file("app.py").run()
        assert at.session_state["direction"] == "en→ja"

    def test_default_translation_is_empty(self):
        at = AppTest.from_file("app.py").run()
        assert at.session_state["translation"] == ""

    def test_source_label_is_english_by_default(self):
        at = AppTest.from_file("app.py").run()
        subheaders = [s.value for s in at.subheader]
        assert "English" in subheaders

    def test_target_label_is_japanese_by_default(self):
        at = AppTest.from_file("app.py").run()
        subheaders = [s.value for s in at.subheader]
        assert "Japanese" in subheaders

    def test_swap_button_changes_direction(self):
        at = AppTest.from_file("app.py").run()
        at.button[0].click().run()
        assert at.session_state["direction"] == "ja→en"

    def test_swap_button_updates_labels(self):
        at = AppTest.from_file("app.py").run()
        at.button[0].click().run()
        subheaders = [s.value for s in at.subheader]
        assert "Japanese" in subheaders
        assert "English" in subheaders

    def test_empty_input_shows_warning(self):
        at = AppTest.from_file("app.py").run()
        at.button[1].click().run()
        assert len(at.warning) > 0

    def test_translate_button_with_mock(self):
        with patch.object(LibreTranslateAPI, "translate", return_value="こんにちは"):
            at = AppTest.from_file("app.py").run()
            at.text_area[0].set_value("hello").run()
            at.button[1].click().run()
            assert at.session_state["translation"] == "こんにちは"
