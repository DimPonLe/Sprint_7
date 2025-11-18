import pytest
import allure
from helpers import CourierAPI
from urls import HOME_URL

@pytest.fixture
@allure.step("Создание API клиента")
def api_client():
    """Клиент для работы с API"""
    return CourierAPI(HOME_URL)

@pytest.fixture
@allure.step("Setup/Teardown для курьеров")
def courier_setup(api_client, request):
    """Фикстура для setup/teardown курьеров"""
    courier_ids_to_delete = []
    
    def _get_courier_id_after_registration(courier_data):
        """Получение ID курьера через авторизацию после успешной регистрации"""
        courier_id = api_client.get_courier_id(courier_data["login"], courier_data["password"])
        
        if courier_id:
            courier_ids_to_delete.append(courier_id)
            return courier_id
        return None
    
    def cleanup():
        """Функция очистки"""
        if courier_ids_to_delete:
            with allure.step(f"Удаление {len(courier_ids_to_delete)} созданных курьеров"):
                for courier_id in courier_ids_to_delete:
                    try:
                        api_client.delete_courier(courier_id)
                        allure.attach(f"Удален курьер с ID: {courier_id}", "Удаление курьера")
                    except Exception as e:
                        allure.attach(f"Ошибка при удалении курьера {courier_id}: {e}", "Ошибка удаления")
    
    # Добавляем финализатор
    request.addfinalizer(cleanup)
    
    # Возвращаем словарь с методами
    return {
        'courier_ids': courier_ids_to_delete,
        'get_courier_id_after_registration': _get_courier_id_after_registration,
        'api_client': api_client
    }