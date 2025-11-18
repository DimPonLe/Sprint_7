import requests
import allure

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