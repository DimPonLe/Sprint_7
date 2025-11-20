import requests
import allure
import random
import string
from datetime import datetime, timedelta

class CourierAPI:
    """Класс для работы с API курьера"""
    
    def __init__(self, base_url):
        self.base_url = base_url
    
    @allure.step("Регистрация курьера")
    def register_courier(self, courier_data):
        """Регистрация нового курьера"""
        url = f"{self.base_url}/api/v1/courier"
        response = requests.post(url, json=courier_data)
        
        # Прикрепляем данные запроса и ответа к отчету
        allure.attach(f"URL: {url}", "Запрос")
        allure.attach(str(courier_data), "Данные курьера")
        allure.attach(f"Status: {response.status_code}", "Ответ")
        allure.attach(response.text, "Тело ответа")
        
        return response
    
    @allure.step("Авторизация курьера")
    def login_courier(self, login, password):
        """Авторизация курьера и получение ID"""
        auth_data = {
            "login": login,
            "password": password
        }
        url = f"{self.base_url}/api/v1/courier/login"
        response = requests.post(url, json=auth_data)
        
        allure.attach(f"URL: {url}", "Запрос")
        allure.attach(str(auth_data), "Данные авторизации")
        allure.attach(f"Status: {response.status_code}", "Ответ")
        
        return response
    
    @allure.step("Удаление курьера по ID: {courier_id}")
    def delete_courier(self, courier_id):
        """Удаление курьера по ID"""
        url = f"{self.base_url}/api/v1/courier/{courier_id}"
        response = requests.delete(url)
        
        allure.attach(f"URL: {url}", "Запрос")
        allure.attach(f"Status: {response.status_code}", "Ответ")
        
        return response
    
    def get_courier_id(self, login, password):
        """Получение ID курьера через авторизацию"""
        response = self.login_courier(login, password)
        if response.status_code == 200:
            try:
                response_json = response.json()
                if "id" in response_json:
                    return response_json["id"]
                else:
                    allure.attach("В ответе отсутствует поле 'id'", "Ошибка")
                    return None
            except Exception as e:
                allure.attach(f"Ошибка парсинга JSON: {e}", "Ошибка")
                return None
        else:
            allure.attach(f"Авторизация не удалась. Status: {response.status_code}", "Ошибка")
            return None

    @allure.step("Создание заказа")
    def create_order(self, order_data):
        """Создание нового заказа"""
        url = f"{self.base_url}/api/v1/orders"
        response = requests.post(url, json=order_data)
        
        allure.attach(f"URL: {url}", "Запрос")
        allure.attach(str(order_data), "Данные заказа")
        allure.attach(f"Status: {response.status_code}", "Ответ")
        allure.attach(response.text, "Тело ответа")
        
        return response
    
    @allure.step("Получение заказа по треку: {track_number}")
    def get_order_by_track(self, track_number):
        """Получение заказа по номеру трека"""
        url = f"{self.base_url}/api/v1/orders/track"
        params = {"t": track_number}
        response = requests.get(url, params=params)
        
        allure.attach(f"URL: {url}?t={track_number}", "Запрос")
        allure.attach(f"Status: {response.status_code}", "Ответ")
        
        return response

    @allure.step("Получение списка заказов")
    def get_orders_list(self, courier_id=None, nearest_station=None, limit=None, page=None):
        """Получение списка заказов"""
        url = f"{self.base_url}/api/v1/orders"
        params = {}
        
        if courier_id is not None:
            params["courierId"] = courier_id
        
        if nearest_station is not None:
            params["nearestStation"] = nearest_station
        
        if limit is not None:
            params["limit"] = limit
        
        if page is not None:
            params["page"] = page
        
        response = requests.get(url, params=params)
        
        allure.attach(f"URL: {url}", "Запрос")
        allure.attach(f"Params: {params}", "Параметры")
        allure.attach(f"Status: {response.status_code}", "Ответ")
        
        return response

   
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