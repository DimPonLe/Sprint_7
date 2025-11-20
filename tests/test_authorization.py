import pytest
import allure
from helpers import get_courier_data, generate_random_string

@allure.feature("Авторизация курьера")
class TestCourierAuthorization:
    """Тесты авторизации курьера"""

    @allure.title("Успешная авторизация курьера")
    @allure.description("Тест проверяет успешную авторизацию зарегистрированного курьера")
    def test_successful_login(self, courier_setup):
        api_client = courier_setup['api_client']
        courier_data = get_courier_data()
        
        response = api_client.register_courier(courier_data)
        assert response.status_code == 201
        
        courier_id = courier_setup['get_courier_id_after_registration'](courier_data)
        assert courier_id is not None
        
        login_response = api_client.login_courier(courier_data["login"], courier_data["password"])
        assert login_response.status_code == 200
        assert login_response.json()["id"] == courier_id

    @allure.title("Авторизация без поля: {missing_field}")
    @allure.description("Тест проверяет авторизацию с отсутствующим обязательным полем")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_login_with_missing_field(self, courier_setup, missing_field):
        api_client = courier_setup['api_client']
        courier_data = get_courier_data()
        
        response = api_client.register_courier(courier_data)
        assert response.status_code == 201
        
        if missing_field == "login":
            login_response = api_client.login_courier("", courier_data["password"])
        else:
            login_response = api_client.login_courier(courier_data["login"], "")
        
        assert login_response.status_code == 400
        assert "Недостаточно данных для входа" in login_response.json()["message"]

    @allure.title("Авторизация с пустым телом запроса")
    @allure.description("Тест проверяет авторизацию с полностью пустым телом запроса")
    def test_login_with_empty_body(self, courier_setup):
        api_client = courier_setup['api_client']
        login_response = api_client.login_courier("", "")
        assert login_response.status_code == 400
        assert "Недостаточно данных для входа" in login_response.json()["message"]

    @allure.title("Авторизация несуществующего пользователя")
    @allure.description("Тест проверяет авторизацию с несуществующими учетными данными")
    def test_login_with_nonexistent_user(self, courier_setup):
        api_client = courier_setup['api_client']
        login_response = api_client.login_courier(f"nonexistent_{generate_random_string(10)}", generate_random_string(10))
        assert login_response.status_code == 404
        assert "Учетная запись не найдена" in login_response.json()["message"]

    @allure.title("Авторизация с неправильным паролем")
    @allure.description("Тест проверяет авторизацию с неправильным паролем")
    def test_login_with_wrong_password(self, courier_setup):
        api_client = courier_setup['api_client']
        courier_data = get_courier_data()
        
        response = api_client.register_courier(courier_data)
        assert response.status_code == 201
        assert courier_setup['get_courier_id_after_registration'](courier_data) is not None
        
        login_response = api_client.login_courier(courier_data["login"], f"wrong_{generate_random_string(5)}")
        assert login_response.status_code == 404
        assert "Учетная запись не найдена" in login_response.json()["message"]