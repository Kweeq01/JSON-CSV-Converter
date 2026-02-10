# JSON ↔ CSV Converter  
A simple CLI tool for converting between **JSON** and **CSV** formats with error checking and color output.  
  
## Functions  
- JSON → CSV conversion  
- CSV → JSON conversion  
- Checking the existence of the file and the correctness of the format  
- Error handling (empty file, incorrect format)  
- Color output of success and error messages (via `colorama')  
  
## Requirements  
- Python 3.8+  
- Libraries:
- `colorama`  
  
Installing `colorama` via pip:

```bash
pip install colorama  
```

## Usage  
Running the program:

python converter.py  
Follow the menu instructions:  
1. Select an action:  
	- `1` — JSON → CSV  
	- `2` — CSV → JSON  
	- `0` — Output  

2. Enter the path to the source file.  
3. If desired, enter the name of the output file (by default, `CsvFile.csv` or `JsonFile.json`).
4. The program will perform the conversion and show the result with colored output.:  
- **Green** — successful completion   
- **Red** — error  
  
### Examples  
**JSON → CSV**  
Select an action 
- 1 - Convert JSON → CSV
- 2 - Convert CSV → JSON
- 0 - Output

- Your choice: 1
	- Enter the path to the JSON file: data.json
	- Enter the name of the output CSV file (Enter = CsvFile.csv): output.csv
	- Successfully converted to output.csv  

**CSV → JSON**    
Select an action
- Your choice: 2
	- Enter the path to the CSV file: data.csv
	- Enter the name of the output JSON file (Enter = JsonFile.json): output.json
	- Successfully converted to output.json
  
**Input errors**  
File not found:
`Error: File not found`  
 - Incorrect file extension:

 `Error: to convert to CSV, you need a file with the extension.json`  
  - Empty CSV or incorrect JSON:  

`Error: CSV file is empty Error: JSON must contain a list of objects`  
  
**License**  
This project is open for personal and educational use.
  
---  
# ru Русская версия  
# JSON ↔ CSV Converter  
Простой CLI-инструмент для конвертации между форматами **JSON** и **CSV** с проверкой ошибок и цветным выводом.  
  
## Функции  
- Конвертация JSON → CSV  
- Конвертация CSV → JSON  
- Проверка существования файла и корректности формата  
- Обработка ошибок (пустой файл, неправильный формат)  
- Цветной вывод сообщений об успехе и ошибках (через `colorama`)  
  
## Требования  
- Python 3.8+  
- Библиотеки:  
  - `colorama`  
  
Установка `colorama` через pip:  
  
    pip install colorama  
## Использование  
Запуск программы:  
  
    python converter.py  
Следуйте инструкциям меню:  
1. Выберите действие:  
	- `1` — JSON → CSV  
	- `2` — CSV → JSON  
	- `0` — Выход  

1. Введите путь к исходному файлу.  
2. При желании введите имя выходного файла (по умолчанию `CsvFile.csv` или `JsonFile.json`).  
3. Программа выполнит конвертацию и покажет результат с цветным выводом:  
- **Зелёный** — успешное завершение   
- **Красный** — ошибка  
  
### Примеры  
**JSON → CSV**  
  Выберите действие 
  - 1 - Конвертировать JSON → CSV
  - 2 - Конвертировать CSV → JSON
  - 0 - Выход
  
  - Ваш выбор: 1
	  - Введите путь к JSON файлу: data.json
	  - Введите имя выходного CSV файла (Enter = CsvFile.csv): output.csv
	  - Успешно конвертировано в output.csv  

**CSV → JSON**    
Выберите действие
- Ваш выбор: 2
- Введите путь к CSV файлу: data.csv
- Введите имя выходного JSON файла (Enter = JsonFile.json): output.json
- Успешно конвертировано в output.json
  
**Ошибки при вводе**  
- Файл не найден:  
	`Ошибка: файл не найден`  
    - Неправильное расширение файла:  
      
    `Ошибка: для конвертации в CSV нужен файл с расширением .json`  
    - Пустой CSV или некорректный JSON:  
      
    `Ошибка: CSV файл пустой Ошибка: JSON должен содержать список объектов`  
  
**Лицензия**  
Этот проект открыт для личного и учебного использования.
