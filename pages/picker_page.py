import allure

from locators import PickerLoc
from pages.base_page import BasePage
from helpers.helper import get_disable_type_name



class PickerPage(BasePage):

    @allure.step('Ждём загрузку')
    def wait_load(self):
        self.wait_presence(PickerLoc.SHOWN)

    @allure.step('Проверяем отрисовку блока с выбором маршрута')
    def check_picker(self):
        return self.find_element(PickerLoc.SHOWN)

    @allure.step('Получаем данные о типе и цене поездки')
    def get_picker_text(self):
        return self.get_text(PickerLoc.TEXT)    

    @allure.step('Получаем информацию о времени в пути')
    def get_picker_duration(self):
        return self.get_text(PickerLoc.DURATION)

    @allure.step('Проверяем, что тариф "Быстрый" - активен')
    def is_quick_active(self):
        return 'active' in self.find_element(PickerLoc.QUICK).get_attribute('class')

    @allure.step('Нажимаем "Оптимальный"')
    def click_opt(self):
        self.click(PickerLoc.OPT)

    @allure.step('Проверяем, что тариф "Оптимальный" - активен')
    def is_opt_active(self):
        return 'active' in self.find_element(PickerLoc.OPT).get_attribute('class')

    @allure.step('Нажимаем "Быстрый"')
    def click_quick(self):
        self.click(PickerLoc.QUICK)

    @allure.step('Нажимаем "Свой"')
    def click_own(self):
        self.wait_clickable(PickerLoc.OWN)
        self.click(PickerLoc.OWN)

    @allure.step('Проверяем, что тариф "Свой" - активен')
    def is_own_active(self):
        return 'active' in self.find_element(PickerLoc.OWN).get_attribute('class')

    @allure.step('Проверяем наличие не активных типов передвижений')
    def check_types_disable_name(self):
        disabled_types = []
        locators = [PickerLoc.CAR, PickerLoc.WALK, PickerLoc.TAXI, PickerLoc.BIKE, PickerLoc.SCOOTER, PickerLoc.DRIVE]
        for locator in locators:
            element = self.get_parent(locator)
            if 'disabled' in element.get_attribute('class'):
                name = get_disable_type_name(locator)
                disabled_types.append(name)            
        return disabled_types

    @allure.step('Проверяем активность кнопки "Вызвать такси"')
    def is_call_taxi_active(self):
        self.wait_clickable(PickerLoc.CALL_TAXI)
        return self.find_element(PickerLoc.CALL_TAXI)

    @allure.step('Нажимаем "Драйв"')
    def click_drive(self):
        self.wait_clickable(PickerLoc.DRIVE)
        self.action_click(PickerLoc.DRIVE)

    @allure.step('Проверяем активность кнопки "Забронировать"')
    def is_drive_active(self):
        self.wait_clickable(PickerLoc.BOOK)
        return self.find_element(PickerLoc.BOOK)

    @allure.step('Нажимаем "Вызвать такси"')
    def click_call_taxi(self):
        self.click(PickerLoc.CALL_TAXI)

    @allure.step('Ждём загрузку')
    def wait_load_own(self):
        self.find_element(PickerLoc.OWN_ACTIVE)



    

    

    

    

   




    

