# Лабораторная работа № 1 по дисциплине «Технологии программирования»

[![Testing the Python code](https://github.com/IvanUnt/PTLab1/actions/workflows/github-actions-testing.yml/badge.svg)](https://github.com/IvanUnt/PTLab1/actions/workflows/github-actions-testing.yml)

Знакомство с системой контроля версий Git и инструментом CI/CD GitHub Actions.

## Постановка задачи

В качестве примера используется проект, рассчитывающий средний рейтинг
студентов по дисциплинам. Список студентов и полученных ими оценок хранится
в файле данных. Проект написан на Python 3, модульное тестирование — с помощью
`pytest`, проверка стиля — `pycodestyle`, автоматизированное тестирование —
GitHub Actions.

В рамках индивидуального задания (вариант 3) в проект добавлены:

1. новый класс-наследник `DataReader`, обрабатывающий входной файл формата
   **XML**;
2. класс расчёта `PerfectStudentCalc`, который **определяет и выводит студента,
   имеющего 100 баллов по всем дисциплинам** (если таких студентов несколько —
   выводится любой из них; если таких студентов нет — выводится сообщение об
   их отсутствии);
3. модульные тесты к добавленным классам (покрыт максимально возможный объём
   кода);
4. UML-диаграмма классов итогового проекта;
5. файл лицензии и `.gitignore`.

## Используемые технологии

- Python 3.10
- `pytest` — модульное тестирование
- `pycodestyle` — проверка соответствия PEP 8
- `coverage` — измерение покрытия кода тестами
- стандартная библиотека `xml.etree.ElementTree` — разбор XML
- Git + GitHub Actions (CI/CD)

## Структура проекта

```
PTLab1/
├── .github/workflows/
│   └── github-actions-testing.yml   # конфиг GitHub Actions
├── data/
│   ├── data.txt                     # данные в текстовом формате
│   └── data.xml                     # данные в формате XML (вариант 3)
├── docs/
│   └── uml.puml                     # UML-диаграмма классов (PlantUML)
├── src/
│   ├── Types.py                     # определение типа DataType
│   ├── DataReader.py                # абстрактный класс читателя
│   ├── TextDataReader.py            # чтение .txt
│   ├── XmlDataReader.py             # чтение .xml (вариант 3)
│   ├── CalcRating.py                # расчёт среднего рейтинга
│   ├── PerfectStudentCalc.py        # поиск студента со 100 баллами (вариант 3)
│   └── main.py                      # точка входа
├── test/
│   ├── test_CalcRating.py
│   ├── test_TextDataReader.py
│   ├── test_XmlDataReader.py
│   ├── test_PerfectStudentCalc.py
│   └── test_main.py
├── requirements.txt
├── setup.cfg                        # настройки pycodestyle
├── LICENSE
└── README.md
```

## UML-диаграмма классов

```mermaid
classDiagram
    class DataReader {
        <<abstract>>
        +read(path: str) DataType
    }
    class TextDataReader {
        +key: str
        +students: DataType
        +read(path: str) DataType
    }
    class XmlDataReader {
        +read(path: str) DataType
    }
    class CalcRating {
        +data: DataType
        +rating: RatingType
        +calc() RatingType
    }
    class PerfectStudentCalc {
        +NO_PERFECT_STUDENT_MESSAGE: str
        +data: DataType
        +calc() str|None
        +result_message() str
    }
    DataReader <|-- TextDataReader
    DataReader <|-- XmlDataReader
    CalcRating ..> DataType
    PerfectStudentCalc ..> DataType
```

Полная версия — в файле `docs/uml.puml`.

## Запуск

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Запуск программы на данных в формате XML (вариант 3)
python src/main.py -p data/data.xml

# Запуск программы на данных в текстовом формате
python src/main.py -p data/data.txt
```

## Тестирование

```bash
# проверка стиля
pycodestyle src test

# модульные тесты
PYTHONPATH=./:./src pytest test

# покрытие
PYTHONPATH=./:./src coverage run -m pytest test
coverage report -m
```

### Результаты

- Все модульные тесты проходят успешно.
- Стиль `pycodestyle` — без замечаний.
- Автоматизированное тестирование настроено через GitHub Actions: при каждом
  push и в pull request выполняются проверка стиля и запуск тестов.

## Выводы

В ходе работы были получены навыки:
- разработки ООП-программ на Python и написания модульных тестов (`pytest`);
- работы с системой контроля версий Git (создание репозитория, ветки,
  фиксация изменений, отправка на удалённый сервер);
- организации непрерывной интеграции (CI) с помощью GitHub Actions;
- обработки данных в формате XML средствами стандартной библиотеки.

Добавленный класс `XmlDataReader` расширяет базовый `DataReader` и не требует
изменения остального кода, что демонстрирует преимущества полиморфизма.
Класс `PerfectStudentCalc` реализует расчётную процедуру варианта 3.
