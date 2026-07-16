from faker import Faker
import random

fake = Faker()

def generate_unique_email():
    first_name = fake.first_name().lower()
    last_name = fake.last_name().lower()
    cohort = 5
    digits = random.randint(100, 999)
    return f"{first_name}_{last_name}_{cohort}_{digits}@yandex.ru"

def generate_valid_password():
    return fake.password(length=random.randint(6, 12))

def generate_invalid_password():
    """Генерирует некорректный пароль (1-5 символов)"""
    # Используем простые символы, чтобы избежать ошибки
    chars = 'abcdefghijklmnopqrstuvwxyz12345'
    length = random.randint(1, 5)
    return ''.join(random.choice(chars) for _ in range(length))

def generate_user_name():
    return fake.first_name()
