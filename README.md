# Emotions MVP

Минимальное веб-приложение на Flask, которое случайно показывает 2 эмоции из локального JSON-справочника.

## Что это

Приложение рендерит одну страницу с кнопкой `Получить Эмоции`.  
После нажатия отправляется `POST` на `/`, и сервер выбирает 2 случайные эмоции из `static/emotions.json`.

## Стек

- Python 3
- Flask
- Jinja2 (шаблон `templates/index.html`)
- Bootstrap 5 (CDN)
- Font Awesome (CDN)

## Структура

```text
app.py
templates/index.html
static/style.css
static/emotions.json
```

## Запуск локально

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Открыть в браузере: `http://127.0.0.1:5000`

## Как работает

- `GET /` показывает кнопку.
- При старте приложение читает и валидирует `static/emotions.json` один раз.
- `POST /` выбирает 2 случайные эмоции через `random.sample`.
- Выбранные эмоции выводятся списком с иконками Font Awesome.

## Текущее состояние

- Это MVP без тестов.
- Валидация данных проверяет уникальность сегментов/эмоций и формат `icon`.
