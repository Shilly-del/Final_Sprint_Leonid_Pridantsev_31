import allure

from locators import TaxiLoc
from pages.base_page import BasePage
from helpers.helper import get_absent_type_name, get_absent_field_name, create_phone_number
from helpers.fetch_interceptor import FetchInterceptor


class TaxiPage(BasePage):

    @allure.step('Ждём загрузку')
    def wait_load(self):
        self.wait_presence(TaxiLoc.WORK)

    @allure.step('Проверяем наличие 6 типов такси в форме заказа')
    def check_taxi_types(self):
        absent_types = []
        locators = [TaxiLoc.WORK, TaxiLoc.SLEEP, TaxiLoc.VACATION, TaxiLoc.TALK, TaxiLoc.CONS, TaxiLoc.GLOSSY]
        for locator in locators:
            try:
                element = self.find_element(locator)
                if not element.is_displayed():
                    name = get_absent_type_name(locator)
                    absent_types.append(name) 
            except:
                name = get_absent_type_name(locator)
                absent_types.append(name)          
        return absent_types

    @allure.step('Наводимся на иконку информации типа такси')
    def move_taxi_info(self):
        self.action_move(TaxiLoc.INFO)

    @allure.step('Ждём появления окна')
    def wait_info(self):
        self.wait_element_visible(TaxiLoc.INFO)

    @allure.step('Получаем текст подзаголовка всплывающего окна с информацией')
    def get_prefix_text(self):
        self.wait_visibility(TaxiLoc.INFO_ACTIVE)
        return self.get_text(TaxiLoc.INFO_ACTIVE)

    @allure.step('Нажимаем тип такси')
    def click_taxi_type(self, locator):
        self.wait_clickable(locator)
        self.click(locator)

    @allure.step('Проверяем наличие требуемых полей под форме заказа такси')
    def check_fields(self):
        absent_fields = []
        locators = [TaxiLoc.PHONE, TaxiLoc.PAYMETHOD, TaxiLoc.COMMENT, TaxiLoc.ORDER_REQ]
        for locator in locators:
            try:
                element = self.find_element(locator)
                if not element.is_displayed():
                    self.wait_visibility(locator)
                    name = get_absent_field_name(locator)
                    absent_fields.append(name) 
            except:
                name = get_absent_field_name(locator)
                absent_fields.append(name)          
        return absent_fields

    @allure.step('Нажимаем тип такси "Рабочий"')
    def click_taxi_work(self):
        self.wait_clickable(TaxiLoc.WORK)
        self.click(TaxiLoc.WORK)

    @allure.step('Нажимаем на поле "Телефон"')
    def click_phone(self):
        self.click(TaxiLoc.PHONE)

    @allure.step('Заполняем поле "Телефон"')
    def set_phone_number(self):
        number = create_phone_number()
        self.wait_visibility(TaxiLoc.PHONE_INPUT)
        self.enter_text(TaxiLoc.PHONE_INPUT, number)

    @allure.step('Нажимаем "Далее"')
    def click_phone_next(self):
        self.click(TaxiLoc.PHONE_NEXT)

    @allure.step('Получаем код из смс')
    def get_sms_code(self):
        result = FetchInterceptor.get_code(self.driver)
        return result

    @allure.step('Заполняем поле "Телефон"')
    def set_sms_code(self):
        code = self.get_sms_code()
        self.wait_visibility(TaxiLoc.PHONE_CODE)
        self.enter_text(TaxiLoc.PHONE_CODE, code)

    @allure.step('Нажимаем "Подвердить"')
    def click_confirm(self):
        self.click(TaxiLoc.PHONE_CONFIRM)

    @allure.step('Вводим номер телефона')
    def set_phone(self):
        self.click_phone()
        self.set_phone_number()
        self.click_phone_next()
        self.set_sms_code()
        self.click_confirm()


    @allure.step('Открываем список "Требования к заказу"')
    def open_order_req(self):
        self.click(TaxiLoc.ORDER_REQ)

    @allure.step('Устанавливаем чек-бокс "Столик для ноутбука"')
    def set_laptop_table(self):
        self.click(TaxiLoc.LAPTABLE)

    @allure.step('Нажимаем "Заказать"')
    def click_order(self):
        self.click(TaxiLoc.ORDER)
    
    @allure.step('Получаем данные о тарифе и цене поездки')
    def get_tariff_price(self):
        return self.get_text(TaxiLoc.PRICE_ACTIVE)

      



    

    

    

    

   




    

