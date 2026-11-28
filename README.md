# Трекер завдань (етап 1)

## Запуск
```bash
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux
pip install -r requirements.txt
python manage.py makemigrations tasks
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
- Адмінка: http://127.0.0.1:8000/admin/
- Список: http://127.0.0.1:8000/
- Створення: http://127.0.0.1:8000/tasks/create/
