import random
import string
from datetime import datetime, timedelta

def generate_random_string(length=10):
    """Генерация случайной строки"""
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length))

def get_courier_data():
    """Генерирует данные для регистрации курьера"""
    return {
        "login": f"courier_{generate_random_string(8)}",
        "password": generate_random_string(10),
        "firstName": f"Name{generate_random_string(5)}"
    }

def get_order_data(color=None):
    """Генерирует данные для создания заказа"""
    # Генерируем дату доставки (завтрашний день)
    delivery_date = (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")
    
    order_data = {
        "firstName": f"FirstName{generate_random_string(5)}",
        "lastName": f"LastName{generate_random_string(5)}", 
        "address": f"Address {random.randint(1, 100)}, apt. {random.randint(1, 100)}",
        "metroStation": random.randint(1, 10),
        "phone": f"+7 900 {random.randint(100, 999)} {random.randint(10, 99)} {random.randint(10, 99)}",
        "rentTime": random.randint(1, 7),
        "deliveryDate": delivery_date,
        "comment": f"Comment {generate_random_string(10)}"
    }
    
    if color is not None:
        order_data["color"] = color
    
    return order_data

def get_login_data(login, password):
    """Генерирует данные для авторизации"""
    return {
        "login": login,
        "password": password
    }

def get_invalid_login_data(missing_field, login=None, password=None):
    """Генерирует неполные данные для авторизации"""
    auth_data = {}
    if missing_field != "login" and login:
        auth_data["login"] = login
    if missing_field != "password" and password:
        auth_data["password"] = password
    return auth_data