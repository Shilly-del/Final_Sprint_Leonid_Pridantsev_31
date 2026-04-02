import allure
import pytest

from constants import RouteData
from pages import MainPage, PickerPage, TaxiPage, TaxiWaitPage, TaxiOrderPage


class TestTaxiWait:

    @allure.title('Проверка формы ожидания такси (Тариф - "Рабочий" + столик для ноутбука)')
    def test_taxi_wait(self, inter):
        '''
        В тесте устанавливается маршрут, реализуется сценарий заказа такси
        по условиям. Проверяется появление окна ожидания машины и соотвествие
        его элементов ТЗ.
        '''
        main = MainPage(inter)
        main.set_route(RouteData.FROM, RouteData.TO)
        
        picker = PickerPage(inter)
        picker.click_call_taxi()

        taxi = TaxiPage(inter)
        taxi.click_taxi_work()
        taxi.set_phone()
        taxi.open_order_req()
        taxi.set_laptop_table()
        taxi.click_order()

        wait = TaxiWaitPage(inter)
        
        assert wait.check_wait_title()
    
    @allure.title('Проверка формы заказа такси (Тариф - "Рабочий" + столик для ноутбука)')
    def test_taxi_order_popup(self, inter):
        '''
        В тесте устанавливается маршрут, реализуется сценарий заказа такси
        по условиям. Проверяется появление окна заказа машины и соотвествие
        его элементов ТЗ.
        '''
        main = MainPage(inter)
        main.set_route(RouteData.FROM, RouteData.TO)
        
        picker = PickerPage(inter)
        picker.click_call_taxi()

        taxi = TaxiPage(inter)
        taxi.click_taxi_work()
        taxi.set_phone()
        taxi.open_order_req()
        taxi.set_laptop_table()
        taxi.click_order()

        order = TaxiOrderPage(inter)
        order.wait_load()
        
        assert order.check_wait_title()

    @allure.title('Проверка цены в форме заказа такси (Тариф - "Рабочий" + столик для ноутбука)')
    def test_taxi_order_price(self, inter):
        '''
        В тесте устанавливается маршрут, реализуется сценарий заказа такси
        по условиям. Нажимаем "Детали заказа", проверяем, что в них указана
        стоимость, которая была при выборе тарифа.
        '''
        main = MainPage(inter)
        main.set_route(RouteData.FROM, RouteData.TO)
        
        picker = PickerPage(inter)
        picker.click_call_taxi()

        taxi = TaxiPage(inter)
        taxi.click_taxi_work()
        tariff = taxi.get_tariff_price()
        taxi.set_phone()
        taxi.open_order_req()
        taxi.set_laptop_table()
        taxi.click_order()

        order = TaxiOrderPage(inter)
        order.wait_load()
        order.click_details()
        details_price = order.get_details_price()
        
        assert tariff.split()[0] in details_price
    
    @allure.title('Проверка кнопки отмены формы заказа такси (Тариф - "Рабочий" + столик для ноутбука)')
    @pytest.mark.xfail(reason='Не срабатывает клик по кнопке "Отменить"')
    def test_taxi_order_cancel(self, inter):
        '''
        В тесте устанавливается маршрут, реализуется сценарий заказа такси
        по условиям. Нажимаем "Отмена", проверяем, что окно заказа такси
        закрывается.
        '''
        main = MainPage(inter)
        main.set_route(RouteData.FROM, RouteData.TO)
        
        picker = PickerPage(inter)
        picker.click_call_taxi()

        taxi = TaxiPage(inter)
        taxi.click_taxi_work()
        taxi.set_phone()
        taxi.open_order_req()
        taxi.set_laptop_table()
        taxi.click_order()

        order = TaxiOrderPage(inter)
        order.wait_load()
        order.click_cancel()
        
        assert order.check_order_cancel()

