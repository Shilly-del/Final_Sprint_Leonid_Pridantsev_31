import allure
import pytest

from constants import RouteData
from pages import MainPage, PickerPage, TaxiPage
from helpers.helper import taxi_types_list

class TestCallTaxi:

    @allure.title('Проверка формы заказа такси')
    def test_call_taxi(self, driver):
        '''
        В тесте устанавливается маршрут, вид маршрута - "Быстрый", нажатием кнопки
        "Вызвать такси" открывается форма вызова такси. Проверяется наличие всех 6
        типов такси.
        '''
        main = MainPage(driver)
        main.set_route(RouteData.FROM, RouteData.TO)
        
        picker = PickerPage(driver)
        picker.click_call_taxi()

        taxi = TaxiPage(driver)
        absent = taxi.check_taxi_types()

        assert len(absent) == 0, f'Не нашёлся тип такси {absent}'
    

    @allure.title('Проверка иконок информации формы заказа такси')
    @pytest.mark.parametrize("taxi_type, expected_text", taxi_types_list())
    @pytest.mark.xfail(reason='Описания тарифов "Сонный" и "Разговорчивый" перепутаны.')
    def test_call_taxi_icon(self, taxi, taxi_type, expected_text):
        '''
        В тесте с помощью фикстуры устанавливается маршрут, нажимается кнопка "Вызвать такси".
      Далее производятся клики по всем 6 типам такси и проверяется соответствие отображаемой
    информации требованиям.
        '''
        taxi.click_taxi_type(taxi_type)
        taxi.move_taxi_info()
        taxi.wait_info()
        assert taxi.get_prefix_text() == expected_text

    @allure.title('Проверка отображения полей под формой заказа такси')
    def test_fields(self, driver):
        '''
        В тесте устанавливается маршрут, вид маршрута "Быстрый", нажимается
        кнопка "Вызвать такси". Проверяется наличие блока с полями Телефон, 
        Способ оплаты, Комментарий водителю, Требования к заказу.
        '''
        main = MainPage(driver)
        main.set_route(RouteData.FROM, RouteData.TO)
        
        picker = PickerPage(driver)
        picker.wait_load()
        picker.click_call_taxi()

        taxi = TaxiPage(driver)
        taxi.wait_load()
 
        absent = taxi.check_fields()
        assert len(absent) == 0, f'Не нашлось поле {absent}'
