# Кейс-задача № 3. Веб-приложение на фреймворке Django

Веб-приложение для ввода, сохранения в БД и персонализированного приветствия пользователей:
- Модель `UserName` с единственным полем `name`;
- Форма ввода имени с кнопкой `Submit` и защитой от CSRF (`{% csrf_token %}`);
- Серверная валидация пустого ввода и CSS-стилизация интерфейса.

## Установка и запуск
```bash
python -m venv venv
source venv/bin/activate  # для Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```
