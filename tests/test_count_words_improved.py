import pytest
from src.word_counter import count_words

class TestCountWordsImproved:
    """Улучшенные тесты для мутационного тестирования"""
    
    @pytest.mark.parametrize("sentence,expected", [
        # Граничные случаи
        ("", 0),
        (" ", 0),
        ("  ", 0),
        ("\t", 0),
        ("\n", 0),
        (" \t\n ", 0),
        
        # Одно слово
        ("a", 1),
        (" a ", 1),
        ("  a  ", 1),
        ("\ta\t", 1),
        ("\na\n", 1),
        
        # Два слова
        ("a b", 2),
        (" a b ", 2),
        ("a  b", 2),
        ("a\tb", 2),
        ("a\nb", 2),
        
        # Три и более слов
        ("a b c", 3),
        ("one two three four", 4),
        ("  one  two  three  ", 3),
        
        # Специальные символы
        ("word1 word2", 2),
        ("word-with-dash", 1),
        ("word_with_underscore", 1),
        ("word.dotted", 1),
        
        # Unicode
        ("привет мир", 2),
        ("hello world", 2),
        ("مرحبا بالعالم", 2),
    ])
    def test_various_inputs(self, sentence, expected):
        """Всестороннее тестирование различных входных данных"""
        result = count_words(sentence)
        assert result == expected, f"Ожидалось {expected}, получено {result} для '{sentence}'"
    
    @pytest.mark.parametrize("invalid_input,error_msg", [
        (123, "Input must be a string"),
        (3.14, "Input must be a string"),
        (None, "Input must be a string"),
        ([], "Input must be a string"),
        ({}, "Input must be a string"),
        (True, "Input must be a string"),
        (False, "Input must be a string"),
    ])
    def test_invalid_inputs(self, invalid_input, error_msg):
        """Тестирование всех типов неверных входных данных"""
        with pytest.raises(TypeError) as exc_info:
            count_words(invalid_input)
        assert error_msg in str(exc_info.value)
    
    def test_large_input(self):
        """Тест большого ввода"""
        # 1000 слов
        large_sentence = "word " * 1000
        assert count_words(large_sentence.strip()) == 1000
        
        # 1000 слов с разным количеством пробелов
        large_sentence = "  word   " * 1000
        assert count_words(large_sentence) == 1000
    
    def test_whitespace_variations(self):
        """Тест различных комбинаций пробельных символов"""
        # Смешанные пробельные символы
        assert count_words("a\tb\nc\rd\fe") == 5
        
        # Множественные пробелы
        assert count_words("a" + " " * 10 + "b") == 2
        
        # Только пробельные символы
        assert count_words("\t\n\r\f\v") == 0
    
    def test_return_type(self):
        """Проверка типа возвращаемого значения"""
        result = count_words("test")
        assert isinstance(result, int)
        assert result == 1
        
        result = count_words("")
        assert isinstance(result, int)
        assert result == 0
    
    def test_idempotence(self):
        """Проверка идемпотентности"""
        sentence = "  test  sentence  "
        result1 = count_words(sentence)
        result2 = count_words(sentence)
        assert result1 == result2 == 2
    
    def test_immutability_of_input(self):
        """Проверка, что входная строка не изменяется"""
        original = "  test  "
        original_copy = original[:]
        result = count_words(original)
        assert original == original_copy  # Строка не должна измениться
        assert result == 1