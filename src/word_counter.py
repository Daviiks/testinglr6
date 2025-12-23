def count_words(sentence: str) -> int:
    """
    Подсчитывает количество слов в предложении.
    Слова разделяются пробелами.
    
    Args:
        sentence: Входная строка
        
    Returns:
        Количество слов в предложении
        
    Raises:
        TypeError: Если входной аргумент не строка
    """
    if not isinstance(sentence, str):
        raise TypeError("Input must be a string")
    
    # Удаляем начальные и конечные пробелы
    cleaned_sentence = sentence.strip()
    
    # Если строка пустая после очистки
    if not cleaned_sentence:
        return 0
    
    # Разделяем по пробелам и фильтруем пустые строки
    words = [word for word in cleaned_sentence.split() if word]
    
    return len(words)