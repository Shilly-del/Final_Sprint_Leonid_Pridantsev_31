import allure

from locators import TaxiOrderLoc, TaxiWaitLoc, OrderDetailsLoc
from pages.base_page import BasePage


class TaxiOrderPage(BasePage):

    @allure.step('Ждём загрузку')
    def wait_load(self):
        self.wait_time_set(TaxiOrderLoc.TITLE)

    @allure.step('Проверяем наличие окна заказа по заголовку')
    def check_wait_title(self):
        return self.find_element(TaxiOrderLoc.TITLE)

    @allure.step('Нажимаем "Детали"')
    def click_details(self):
        self.click(TaxiWaitLoc.DETAILS)

    @allure.step('Получаем данные о цене поездки')
    def get_details_price(self):
        return self.get_text(OrderDetailsLoc.PRICE)

    @allure.step('Нажимаем "Отменить"')
    def click_cancel(self):
        self.click(TaxiOrderLoc.CANCEL)

    @allure.step('Проверяем закрытие окна')
    def check_order_cancel(self):
        return self.wait_staleness(TaxiOrderLoc.TITLE)


    

    

    

    

    

    

   




    

