@echo off
chcp 65001 > nul
echo Сборка автономного EXE-файла для лабораторной работы...
echo.

REM Проверяем PyInstaller
python -c "import pyinstaller" 2>nul
if errorlevel 1 (
    echo Установка PyInstaller...
    pip install pyinstaller
)

echo.
echo Очистка предыдущих сборок...
if exist "build" rmdir /s /q build
if exist "dist" rmdir /s /q dist
if exist "lab_work.spec" del lab_work.spec

echo.
echo Сборка EXE-файла...
echo Это займет несколько минут...

pyinstaller ^
    --onefile ^
    --console ^
    --name="LabWork" ^
    --add-data="src;src" ^
    --add-data="tests;tests" ^
    --add-data="C:\Users\LENOVO\Downloads\python\Python310\Lib\site-packages\coverage;coverage" ^
    --hidden-import=pytest ^
    --hidden-import=pytest_cov ^
    --hidden-import=coverage ^
    --hidden-import=mutpy ^
    --hidden-import=mutpy.commandline ^
    --hidden-import=src.word_counter ^
    --collect-all=mutpy ^
    --collect-all=coverage ^
    --clean ^
    run_lab.py

if errorlevel 1 (
    echo.
    echo ❌ Ошибка при сборке!
    pause
    exit /b 1
)

echo.
echo Сборка завершена успешно!
echo.
echo Созданные файлы:
echo - dist\LabWork.exe - автономный EXE-файл
echo - build\ - временные файлы сборки
echo.

echo Создание архива для университета...
if exist "lab_work_university.zip" del lab_work_university.zip

mkdir "University_Lab" 2>nul
copy "dist\LabWork.exe" "University_Lab\"
xcopy "src" "University_Lab\src\" /E /I /Y
xcopy "tests" "University_Lab\tests\" /E /I /Y
copy "README.md" "University_Lab\" 2>nul >nul

echo # Лабораторная работа: Тестирование функции count_words > "University_Lab\ИНСТРУКЦИЯ.txt"
echo. >> "University_Lab\ИНСТРУКЦИЯ.txt"
echo Для запуска: >> "University_Lab\ИНСТРУКЦИЯ.txt"
echo 1. Распакуйте архив в любую папку >> "University_Lab\ИНСТРУКЦИЯ.txt"
echo 2. Запустите файл LabWork.exe >> "University_Lab\ИНСТРУКЦИЯ.txt"
echo 3. Выберите нужный пункт меню >> "University_Lab\ИНСТРУКЦИЯ.txt"
echo. >> "University_Lab\ИНСТРУКЦИЯ.txt"
echo Интернет НЕ требуется! >> "University_Lab\ИНСТРУКЦИЯ.txt"

powershell "Compress-Archive -Path 'University_Lab\*' -DestinationPath 'lab_work_university.zip' -Force"

echo.
echo Создан архив: lab_work_university.zip
echo Размер: %%~z0 bytes
echo.
echo ИНСТРУКЦИЯ ДЛЯ УНИВЕРСИТЕТА:
echo 1. Скачайте архив lab_work_university.zip
echo 2. Распакуйте в любую папку
echo 3. Запустите LabWork.exe
echo 4. Выберите действие из меню
echo.
echo ВАЖНО: Не удаляйте папки src и tests рядом с EXE-файлом!
echo.

pause