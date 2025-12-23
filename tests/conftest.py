import pytest

@pytest.fixture(scope="session")
def session_fixture():
    """Фикстура уровня сессии - выполняется один раз за сессию тестов"""
    print("\n--- Session fixture setup ---")
    yield {
        "app_name": "Word Counter",
        "version": "1.0.0"
    }
    print("\n--- Session fixture teardown ---")

@pytest.fixture(scope="module")
def module_fixture():
    """Фикстура уровня модуля - выполняется один раз за модуль тестов"""
    print("\n--- Module fixture setup ---")
    yield {
        "test_module": "count_words_tests"
    }
    print("\n--- Module fixture teardown ---")

@pytest.fixture(scope="class")
def class_fixture():
    """Фикстура уровня класса - выполняется один раз для каждого класса тестов"""
    print("\n--- Class fixture setup ---")
    yield {
        "test_class": "CountWordsTest"
    }
    print("\n--- Class fixture teardown ---")

@pytest.fixture(scope="function")
def function_fixture():
    """Фикстура уровня функции - выполняется для каждого теста"""
    print("\n--- Function fixture setup ---")
    yield {
        "test_id": "function_level"
    }
    print("\n--- Function fixture teardown ---")

# Подготовленные наборы данных для тестов
@pytest.fixture
def normal_sentences():
    return [
        ("Hello world", 2),
        ("Python is awesome", 3),
        ("I love programming", 3),
        ("This is a test sentence", 5),
    ]

@pytest.fixture
def edge_cases():
    """Фикстура с граничными случаями"""
    return [
        ("", 0),                    # Пустая строка
        ("   ", 0),                 # Только пробелы
        ("  hello  ", 1),           # С пробелами вокруг
        ("one", 1),                 # Одно слово
        ("a b c d e", 5),           # Много коротких слов
    ]

@pytest.fixture
def special_cases():
    """Фикстура со специальными случаями"""
    return [
        ("Hello\tworld", 2),        # Табуляция вместо пробелов
        ("Hello\nworld", 2),        # Новая строка
        ("  multiple   spaces  ", 2), # Несколько пробелов подряд
        ("word1 word2 word3", 3),   # Слова с цифрами
        ("word-with-dash", 1),      # Слово с дефисами
    ]

@pytest.fixture
def error_cases():
    """Фикстура с ошибочными случаями"""
    return [
        123,                        # Число
        3.14,                       # Float
        None,                       # None
        [],                         # Список
        {},                         # Словарь
        True,                       # Boolean
    ]