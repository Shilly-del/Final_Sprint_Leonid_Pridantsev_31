import allure

from locators import TaxiWaitLoc
from pages.base_page import BasePage


class TaxiWaitPage(BasePage):

    @allure.step('Ждём загрузку')
    def wait_load(self):
        self.wait_presence(TaxiWaitLoc.TITLE)

    @allure.step('Проверяем наличие окна ожидания по заголовку')
    def check_wait_title(self):
        return self.find_element(TaxiWaitLoc.TITLE)

    

    

    

    

    

   




    

