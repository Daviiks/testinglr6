#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys
import os
import subprocess
import tempfile
import shutil
from pathlib import Path

# Критически важно: определяем базовую директорию
def get_base_dir():
    """Определяем корневую директорию программы"""
    if getattr(sys, 'frozen', False):
        # Если мы EXE-файл, базовый путь - где лежит EXE
        return os.path.dirname(sys.executable)
    else:
        # Если мы скрипт, базовый путь - где лежит скрипт
        return os.path.dirname(os.path.abspath(__file__))

def setup_environment():
    """Настраиваем окружение для работы"""
    base_dir = get_base_dir()
    
    # Добавляем пути для импорта
    sys.path.insert(0, os.path.join(base_dir, 'src'))
    sys.path.insert(0, os.path.join(base_dir, 'tests'))
    
    # Устанавливаем рабочую директорию
    os.chdir(base_dir)
    
    # Создаем необходимые папки
    folders = ['reports', 'coverage_html_report', 'mutpy_reports']
    for folder in folders:
        os.makedirs(os.path.join(base_dir, folder), exist_ok=True)
    
    return base_dir

def run_pytest(base_dir):
    """Запуск pytest напрямую, без subprocess"""
    print("\n" + "="*60)
    print("ЗАПУСК МОДУЛЬНЫХ ТЕСТОВ")
    print("="*60)
    
    try:
        # Импортируем pytest и запускаем его программно
        import pytest
        
        # Аргументы для pytest
        args = [
            'tests/',
            '-v',
            '--tb=short',  # короткий traceback
        ]
        
        print(f"Запускаю pytest с аргументами: {' '.join(args)}")
        print("-" * 60)
        
        # Запускаем pytest
        exit_code = pytest.main(args)
        
        if exit_code == 0:
            print("\nВсе тесты пройдены успешно!")
        else:
            print(f"\nТесты завершились с кодом ошибки: {exit_code}")
            
        return exit_code == 0
        
    except ImportError as e:
        print(f"\n❌ Ошибка: Не удалось импортировать pytest")
        print(f"   {e}")
        return False
    except Exception as e:
        print(f"\n❌ Неожиданная ошибка: {e}")
        import traceback
        traceback.print_exc()
        return False

def run_coverage_directly(base_dir):
    """Запуск coverage напрямую"""
    print("\n" + "="*60)
    print("ИЗМЕРЕНИЕ ПОКРЫТИЯ КОДА")
    print("="*60)
    
    try:
        import coverage
        import pytest
        
        # Создаем объект coverage
        cov = coverage.Coverage(
            source=['src'],
            omit=['*/test_*.py', '*/__pycache__/*'],
            data_file=os.path.join(base_dir, '.coverage')
        )
        
        # Начинаем измерение
        cov.start()
        
        print("Запуск тестов под coverage...")
        
        # Запускаем тесты
        pytest.main(['tests/', '--quiet'])
        
        # Останавливаем измерение
        cov.stop()
        
        # Сохраняем данные
        cov.save()
        
        # Консольный отчет
        print("\nОтчет о покрытии кода:")
        cov.report()
        
        # HTML отчет
        cov.html_report(directory=os.path.join(base_dir, 'coverage_html_report'))
        print(f"\nHTML отчет создан: {os.path.join(base_dir, 'coverage_html_report', 'index.html')}")
        
        # JSON отчет
        cov.json_report(outfile=os.path.join(base_dir, 'reports', 'coverage.json'))
        
        # Анализ покрытия
        try:
            import json
            with open(os.path.join(base_dir, 'reports', 'coverage.json'), 'r') as f:
                data = json.load(f)
            coverage_pct = data['totals']['percent_covered']
            print(f"\nОбщее покрытие: {coverage_pct:.1f}%")
            
            if coverage_pct >= 95:
                print("Отлично! Покрытие выше 95%")
            elif coverage_pct >= 80:
                print("Хорошо, но можно улучшить")
            else:
                print("Покрытие слишком низкое")
        except:
            pass
            
        return True
        
    except ImportError as e:
        print(f"\n❌ Ошибка: Не удалось импортировать coverage или pytest")
        return False
    except Exception as e:
        print(f"\n❌ Ошибка при измерении покрытия: {e}")
        import traceback
        traceback.print_exc()
        return False

def run_mutation_testing(base_dir):
    """Запуск мутационного тестирования (исправленная версия)"""
    print("\n" + "="*60)
    print("МУТАЦИОННОЕ ТЕСТИРОВАНИЕ")
    print("="*60)
    
    try:
        # Пробуем импортировать mutpy
        import mutpy
        from mutpy import commandline
        
        print("Запуск мутационного тестирования через командную строку...")
        
        # Создаем аргументы командной строки для mutpy
        args = [
            'mut.py',
            '--target', 'src.word_counter',
            '--unit-test', 'tests.test_count_words',
            '--runner', 'pytest',
            '--report-html', os.path.join(base_dir, 'mutpy_reports'),
            '--coverage',
            '--show-mutants',
        ]
        
        print(f"Аргументы: {' '.join(args[1:])}")
        print("-" * 60)
        
        # Запускаем mutpy через его интерфейс командной строки
        import sys
        old_argv = sys.argv
        sys.argv = args
        
        try:
            commandline.main(args)
        finally:
            sys.argv = old_argv
        
        print("\nМутационное тестирование завершено!")
        return True
        
    except ImportError:
        print("MutPy не найден. Пропускаем мутационное тестирование.")
        print("   Установите: pip install mutpy")
        return False
    except Exception as e:
        print(f"Ошибка при мутационном тестировании: {e}")
        print("\nАльтернативный вариант - упрощенное мутационное тестирование:")
        run_simple_mutation_test(base_dir)
        return False

def run_simple_mutation_test(base_dir):
    """Упрощенное мутационное тестирование для демонстрации"""
    print("\n" + "="*40)
    print("УПРОЩЕННОЕ МУТАЦИОННОЕ ТЕСТИРОВАНИЕ")
    print("="*40)
    
    try:
        from src.word_counter import count_words
        import copy
        
        # Оригинальная функция
        original_function = count_words
        
        # Создаем "мутантов" - измененные версии функции
        mutants = []
        
        # Мутант 1: всегда возвращает 0
        def mutant1(sentence):
            return 0
        
        # Мутант 2: считает пробелы вместо слов
        def mutant2(sentence):
            if not isinstance(sentence, str):
                raise TypeError("Input must be a string")
            return sentence.count(' ')
        
        # Мутант 3: игнорирует strip()
        def mutant3(sentence):
            if not isinstance(sentence, str):
                raise TypeError("Input must be a string")
            if not sentence:  # без strip!
                return 0
            words = [word for word in sentence.split() if word]
            return len(words)
        
        mutants = [
            ("Мутант 1: Всегда возвращает 0", mutant1),
            ("Мутант 2: Считает пробелы", mutant2),
            ("Мутант 3: Без strip()", mutant3),
        ]
        
        # Тестовые данные
        test_cases = [
            ("Hello world", 2),
            ("", 0),
            ("   ", 0),
            ("a b c d e", 5),
        ]
        
        killed = 0
        total = len(mutants)
        
        for mutant_name, mutant_func in mutants:
            print(f"\n🔬 Тестируем {mutant_name}:")
            survived = True
            
            for test_input, expected in test_cases:
                try:
                    result = mutant_func(test_input)
                    if result == expected:
                        print(f"Тест '{test_input}' не убил мутанта")
                    else:
                        print(f"Тест '{test_input}' убил мутанта!")
                        survived = False
                        break
                except Exception as e:
                    print(f"Мутант вызвал исключение: {e}")
                    survived = False
                    break
            
            if survived:
                print(f"МУТАНТ ВЫЖИЛ!")
            else:
                killed += 1
        
        print(f"\nРезультаты:")
        print(f"Всего мутантов: {total}")
        print(f"Убито: {killed}")
        print(f"Выжило: {total - killed}")
        
        if total > 0:
            score = (killed / total) * 100
            print(f"Mutation Score: {score:.1f}%")
            
        return True
        
    except Exception as e:
        print(f"Ошибка в упрощенном тестировании: {e}")
        return False

def simple_test_demo():
    """Простая демонстрация работы функции (на случай проблем с pytest)"""
    print("\n" + "="*60)
    print("ДЕМОНСТРАЦИЯ РАБОТЫ ФУНКЦИИ count_words")
    print("="*60)
    
    try:
        from src.word_counter import count_words
        
        test_cases = [
            ("Hello world", 2),
            ("", 0),
            ("   ", 0),
            ("Python is awesome", 3),
            ("  spaces  around  ", 2),
        ]
        
        all_passed = True
        for text, expected in test_cases:
            result = count_words(text)
            status = "Passed" if result == expected else "Failed"
            print(f"{status} '{text}' -> {result} (ожидалось {expected})")
            if result != expected:
                all_passed = False
        
        if all_passed:
            print("\nВсе демо-тесты пройдены!")
        else:
            print("\nНекоторые тесты не прошли")
            
        # Тест на исключение
        print("\nТест на TypeError:")
        try:
            count_words(123)
            print("Ожидалось TypeError, но его не было")
        except TypeError as e:
            print(f"TypeError пойман: {e}")
        except Exception as e:
            print(f"Поймано другое исключение: {type(e).__name__}: {e}")
            
    except ImportError as e:
        print(f"Не удалось импортировать функцию: {e}")
    except Exception as e:
        print(f"Ошибка: {e}")

def main_menu():
    """Главное меню программы"""
    base_dir = setup_environment()
    
    while True:
        print("\n" + "="*70)
        print("ЛАБОРАТОРНАЯ РАБОТА: ТЕСТИРОВАНИЕ ФУНКЦИИ count_words")
        print(f"Рабочая директория: {base_dir}")
        print("="*70)
        
        print("\n1. Запустить модульные тесты (pytest)")
        print("2. Запустить тесты с измерением покрытия")
        print("3. Мутационное тестирование")
        print("4. Простая демонстрация работы функции")
        print("5. Показать структуру проекта")
        print("6. Выход")
        
        try:
            choice = input("\nВыберите действие (1-6): ").strip()
            
            if choice == "1":
                run_pytest(base_dir)
            elif choice == "2":
                run_coverage_directly(base_dir)
            elif choice == "3":
                run_mutation_testing(base_dir)
            elif choice == "4":
                simple_test_demo()
            elif choice == "5":
                show_project_structure(base_dir)
            elif choice == "6":
                print("\nВыход из программы...")
                break
            else:
                print("Неверный выбор. Попробуйте снова.")
                
        except KeyboardInterrupt:
            print("\n\nПрограмма прервана.")
            break
        except Exception as e:
            print(f"\nОшибка: {e}")

def show_project_structure(base_dir):
    """Показывает структуру проекта"""
    print("\n" + "="*60)
    print("СТРУКТУРА ПРОЕКТА")
    print("="*60)
    
    for root, dirs, files in os.walk(base_dir):
        # Пропускаем служебные папки
        dirs[:] = [d for d in dirs if not d.startswith('.') and d not in ['__pycache__', 'build', 'dist']]
        
        level = root.replace(base_dir, '').count(os.sep)
        indent = ' ' * 2 * level
        print(f"{indent}{os.path.basename(root)}/")
        
        subindent = ' ' * 2 * (level + 1)
        for file in files[:10]:  # Показываем только первые 10 файлов
            if not file.endswith(('.pyc', '.pyo')):
                print(f"{subindent}{file}")
        
        if len(files) > 10:
            print(f"{subindent}... и еще {len(files) - 10} файлов")

if __name__ == "__main__":
    # Устанавливаем кодировку для Windows
    if sys.platform == "win32":
        import codecs
        sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
        sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')
    
    try:
        main_menu()
    except Exception as e:
        print(f"\n❌ Критическая ошибка: {e}")
        import traceback
        traceback.print_exc()
        input("\nНажмите Enter для выхода...")