# Задание 3. REST. FastAPI. Swagger
**Выполнил студент группы P4207 Князев Илья.**

**Ссылка на репозиторий: https://github.com/EXEamp1e/glossary_FastAPI**

## Развертывание
1. Устанавливаем необходимые зависимости:
```bash
pip install -r requirements.txt
```
2. Запуск:
```bash
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```
3. Также можно использовать Docker:
```bash
docker-compose up --build
```
4. API описано с помощью Swagger (доступен по /docs)