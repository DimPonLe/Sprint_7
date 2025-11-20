import pytest
import allure
from helpers import get_order_data

@allure.feature("Заказы (создание и получение массива)")
class TestOrderCreation:

    @allure.title("Создание заказа с цветом: {color}")
    @allure.description("Тестирует создание заказа с разными вариантами цвета")
    @pytest.mark.parametrize("color", [
        ["BLACK"],
        ["GREY"], 
        ["BLACK", "GREY"],
        None
    ])
    def test_create_order_with_different_colors(self, api_client, color):
        """Тестирует создание заказа с разными вариантами цвета"""
        order_data = get_order_data(color)
        response = api_client.create_order(order_data)
        assert response.status_code == 201
        response_body = response.json()
        assert "track" in response_body, "В ответе отсутствует поле 'track'"
        assert isinstance(response_body["track"], int), "Поле 'track' должно быть числом"
        assert response_body["track"] > 0, "Номер трека должен быть положительным числом"

    @allure.title("Проверка структуры ответа при создании заказа")
    @allure.description("Тестирует структуру ответа - наличие поле track")
    def test_create_order_response_structure(self, api_client):
        """Тестирует структуру ответа - только поле track"""
        order_data = get_order_data(["BLACK"])
        response = api_client.create_order(order_data)
        assert response.status_code == 201
        assert set(response.json().keys()) == {"track"}

    @allure.title("Получение списка заказов")
    @allure.description("Тест проверяет что возвращается массив заказов")
    def test_get_orders_list_returns_orders_array(self, api_client):
        response = api_client.get_orders_list()
        
        assert response.status_code == 200
        
        response_body = response.json()
        assert "orders" in response_body
        assert isinstance(response_body["orders"], list)
        
        orders_list = response_body["orders"]
        
        if len(orders_list) > 0:
            first_order = orders_list[0]
            expected_fields = [
                "id", "courierId", "firstName", "lastName", "address", 
                "metroStation", "phone", "rentTime", "deliveryDate", 
                "track", "color", "comment", "createdAt", "updatedAt", "status"
            ]
            
            for field in expected_fields:
                assert field in first_order