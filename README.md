# Games Catalog (PS1/PSP)

Каталог игр для PlayStation и PSP с данными из внешнего API RAWG, поиском и фильтрацией.

## Возможности

- Импорт данных об играх из RAWG API с защитой от дублей по внешнему ID
- Связь «многие ко многим» между играми и платформами — мультиплатформенные игры (например, порты с PS1 на PSP) корректно отображаются на всех своих платформах
- Поиск игр по названию
- Фильтрация по платформе
- Детальная страница игры с обложкой, датой выхода и рейтингом
- Легко расширяемый список платформ (добавление новой — одна строка в конфиге)

## Стек

Backend: Python, Flask, Flask-SQLAlchemy
Frontend: Jinja2 (server-side templates)
База данных: SQLite
Внешний API: RAWG Video Games Database

## Установка и запуск

```bash
git clone https://github.com/VitoPoz/games-catalog.git
cd games-catalog
python -m venv venv
venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Получи бесплатный API-ключ на [rawg.io/apidocs](https://rawg.io/apidocs) и создай файл `.env`:

```bash
RAWG_API_KEY=твой_ключ
```

Импортируй данные:
```bash
python import_games.py
```

Запусти сайт:
```bash
python app.py
```

Каталог будет доступен на `http://127.0.0.1:5000`

## Планы по развитию

- Добавление других платформ (Sega Saturn, Dreamcast и др.) — архитектура уже это поддерживает
- Информация о разработчиках и инструментарии, которым они пользовались
- Пагинация для больших списков игр
- Деплой на публичный хостинг