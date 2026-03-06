# Базовий образ Linux з Python 3.12
FROM python:3.12-slim

# Створюємо папку з прізвищем
RUN mkdir /Maluga

# Копіюємо код програми у цю папку
COPY translator.py /Maluga/

# Переходимо у папку проекту
WORKDIR /Maluga

# Встановлюємо потрібну бібліотеку
RUN pip install --no-cache-dir googletrans==3.1.0a0

# Команда запуску програми
CMD ["python", "translator.py"]