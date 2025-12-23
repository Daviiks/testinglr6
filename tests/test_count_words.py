import pytest
from src.word_counter import count_words

class TestCountWordsBasic:
    """Базовые тесты функции count_words"""
    
    def test_empty_string(self):
        """Тест пустой строки"""
        assert count_words("") == 0
    
    def test_only_spaces(self):
        """Тест строки только с пробелами"""
        assert count_words("   ") == 0
    
    def test_single_word(self):
        """Тест одного слова"""
        assert count_words("Hello") == 1
        assert count_words("  Hello  ") == 1
    
    def test_multiple_words(self):
        """Тест нескольких слов"""
        assert count_words("Hello world") == 2
        assert count_words("Python is awesome") == 3
    
    def test_multiple_spaces(self):
        """Тест с несколькими пробелами между словами"""
        assert count_words("Hello   world") == 2
        assert count_words("  Multiple   spaces   between   words  ") == 4
    
    def test_tab_and_newline(self):
        """Тест с табуляцией и новой строкой"""
        assert count_words("Hello\tworld") == 2
        assert count_words("Hello\nworld") == 2

class TestCountWordsErrors:
    """Тесты на возникновение исключений"""
    
    def test_not_string_input(self):
        """Тест на неправильный тип входных данных"""
        with pytest.raises(TypeError):
            count_words(123)
        
        with pytest.raises(TypeError):
            count_words(3.14)
        
        with pytest.raises(TypeError):
            count_words(None)
        
        with pytest.raises(TypeError):
            count_words([])
        
        with pytest.raises(TypeError):
            count_words({})
        
        with pytest.raises(TypeError):
            count_words(True)
    
    def test_error_message(self):
        """Тест сообщения об ошибке"""
        with pytest.raises(TypeError) as exc_info:
            count_words(123)
        assert "Input must be a string" in str(exc_info.value)

@pytest.mark.parametrize("sentence,expected", [
    ("", 0),
    ("hello", 1),
    ("hello world", 2),
    ("  hello  world  ", 2),
    ("a b c d e", 5),
    ("word-with-dash", 1),
    ("word1 word2 word3", 3),
])
def test_parametrized(sentence, expected):
    """Параметризованные тесты"""
    assert count_words(sentence) == expected