import pytest
import allure
from data import get_courier_data

@allure.feature("Регистрация курьера")
class TestCourierRegistration:
    """Тесты регистрации курьера"""

    @allure.title("Успешная регистрация курьера")
    def test_successful_registration(self, courier_setup):
        api_client = courier_setup['api_client']
        get_courier_id = courier_setup['get_courier_id_after_registration']
        
        courier_data = get_courier_data()
        response = api_client.register_courier(courier_data)
        
        assert response.status_code == 201
        assert response.json().get("ok") == True
        assert get_courier_id(courier_data) is not None

    @allure.title("Регистрация дубликата курьера")
    def test_duplicate_courier_registration(self, courier_setup):
        api_client = courier_setup['api_client']
        get_courier_id = courier_setup['get_courier_id_after_registration']
        
        courier_data = get_courier_data()
        first_response = api_client.register_courier(courier_data)
        assert first_response.status_code == 201
        
        courier_id = get_courier_id(courier_data)
        assert courier_id is not None
        
        second_response = api_client.register_courier(courier_data)
        assert second_response.status_code == 409
        assert "Этот логин уже используется" in second_response.json()["message"]

    @allure.title("Конфликт логинов при регистрации")
    def test_duplicate_login_different_other_fields(self, courier_setup):
        api_client = courier_setup['api_client']
        get_courier_id = courier_setup['get_courier_id_after_registration']
        from data import generate_random_string
        
        common_login = f"common_{generate_random_string(10)}"
        first_courier_data = get_courier_data()
        first_courier_data["login"] = common_login
        
        second_courier_data = get_courier_data()
        second_courier_data["login"] = common_login
        
        first_response = api_client.register_courier(first_courier_data)
        assert first_response.status_code == 201
        assert get_courier_id(first_courier_data) is not None
        
        second_response = api_client.register_courier(second_courier_data)
        assert second_response.status_code == 409
        assert "Этот логин уже используется" in second_response.json()["message"]

    @allure.title("Регистрация с пустым полем: {empty_field}")
    @pytest.mark.parametrize("empty_field", ["login", "password", "firstName"])
    def test_registration_with_empty_field(self, courier_setup, empty_field):
        api_client = courier_setup['api_client']
        courier_data = get_courier_data()
        
        invalid_data = courier_data.copy()
        invalid_data[empty_field] = ""
        
        response = api_client.register_courier(invalid_data)

        if empty_field == "firstName" and response.status_code == 201:
            allure.dynamic.title(f"🚨 БАГ ПОДТВЕРЖДЕН с полем: {empty_field}")
            allure.attach("ОБНАРУЖЕН БАГ! Поле firstName не валидируется", "Баг-репорт")

        assert response.status_code == 400
        assert "Недостаточно данных для создания учетной записи" in response.json()["message"]