import pytest
from src.word_counter import count_words

class TestCountWordsWithFixtures:
    """Тесты с использованием фикстур"""
    
    def test_with_session_fixture(self, session_fixture):
        """Тест с фикстурой уровня сессии"""
        print(f"Testing with app: {session_fixture['app_name']}")
        assert count_words("test") == 1
    
    def test_with_module_fixture(self, module_fixture):
        """Тест с фикстурой уровня модуля"""
        print(f"Testing in module: {module_fixture['test_module']}")
        assert count_words("module test") == 2
    
    def test_with_class_fixture(self, class_fixture):
        """Тест с фикстурой уровня класса"""
        print(f"Testing in class: {class_fixture['test_class']}")
        assert count_words("class test") == 2
    
    def test_with_function_fixture(self, function_fixture):
        """Тест с фикстурой уровня функции"""
        print(f"Test ID: {function_fixture['test_id']}")
        assert count_words("function test") == 2
    
    @pytest.mark.parametrize("sentence,expected", [
        ("Hello world", 2),
        ("Python is awesome", 3),
        ("I love programming", 3),
        ("This is a test sentence", 5),
    ])
    def test_with_normal_sentences(self, sentence, expected, normal_sentences):
        """Тест с нормальными предложениями через параметризацию"""
        assert count_words(sentence) == expected
    
    def test_normal_sentences_fixture(self, normal_sentences):
        """Тест с фикстурой нормальных предложений"""
        for sentence, expected in normal_sentences:
            assert count_words(sentence) == expected
    
    def test_edge_cases_fixture(self, edge_cases):
        """Тест с фикстурой граничных случаев"""
        for sentence, expected in edge_cases:
            assert count_words(sentence) == expected
    
    def test_special_cases_fixture(self, special_cases):
        """Тест с фикстурой специальных случаев"""
        for sentence, expected in special_cases:
            assert count_words(sentence) == expected
    
    def test_error_cases_fixture(self, error_cases):
        """Тест с фикстурой ошибочных случаев"""
        for invalid_input in error_cases:
            with pytest.raises(TypeError):
                count_words(invalid_input)
    
    @pytest.mark.parametrize("invalid_input", [
        123, 3.14, None, [], {}, True
    ])
    def test_error_cases_parametrized(self, invalid_input):
        """Параметризованные тесты ошибочных случаев"""
        with pytest.raises(TypeError):
            count_words(invalid_input)

@pytest.mark.slow
class TestComprehensive:
    """Комплексные тесты"""
    
    def test_very_long_sentence(self):
        """Тест очень длинного предложения"""
        long_sentence = " ".join(["word"] * 100)
        assert count_words(long_sentence) == 100
    
    def test_mixed_whitespace(self):
        """Тест со смешанными пробельными символами"""
        assert count_words("hello\tworld\npython") == 3
    
    def test_unicode_characters(self):
        """Тест с Unicode символами"""
        assert count_words("привет мир") == 2
        assert count_words("hello world") == 2