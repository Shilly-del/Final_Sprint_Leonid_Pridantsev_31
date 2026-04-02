import allure

from locators import MainLoc
from pages.base_page import BasePage



class MainPage(BasePage):

    @allure.step('Ждём загрузку')
    def wait_load(self):
        self.wait_presence(MainLoc.FROM)

    @allure.step('Заполняем поле "Откуда"')
    def set_from(self, address):
        self.enter_text(MainLoc.FROM, address)
   
    @allure.step('Заполняем поле "Куда"')
    def set_to(self, address):
        self.enter_text(MainLoc.TO, address)

    @allure.step('Заполняем маршрут')
    def set_route(self, address_from, address_to):
        self.set_from(address_from)
        self.set_to(address_to)

    @allure.step('Получаем текст точки "Откуда"')
    def get_text_from(self):
        return self.get_text(MainLoc.MAP_FROM)

    @allure.step('Получаем текст точки "Куда"')
    def get_text_to(self):
        return self.get_text(MainLoc.MAP_TO)

   




    

