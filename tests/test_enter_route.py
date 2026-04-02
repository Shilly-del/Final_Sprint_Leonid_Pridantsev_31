import allure

from constants import RouteData
from pages import MainPage

class TestEnterRoute:

    @allure.title('Проверка построения маршрута на карте')
    def test_enter_route(self, driver):
        '''
        В тесте выстраивается маршрут, после чего проверяется наличие 
        на карте точек маршрута и их соотвествие введённым данным.
        '''
        main = MainPage(driver)
        main.set_route(RouteData.FROM, RouteData.TO)

        map_text_from = main.get_text_from()
        map_text_to = main.get_text_to()

        assert RouteData.FROM.lower() in map_text_from.lower()
        assert RouteData.TO.lower() in map_text_to.lower()