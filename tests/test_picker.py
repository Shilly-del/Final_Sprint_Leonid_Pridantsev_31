import allure

from constants import RouteData, SameAddresses
from pages import MainPage, PickerPage


class TestPicker:

    @allure.title('Проверка отрисовки блока с выбором маршрута')
    def test_picker_shown(self, driver):
        '''
        В тесте устанавливается маршрут, после чего проверяется отрисовка 
        блока с выбором маршрута.
        '''
        main = MainPage(driver)
        main.set_route(RouteData.FROM, RouteData.TO)

        picker = PickerPage(driver)

        assert picker.check_picker()

    @allure.title('Проверка данных блока с выбором маршрута при вводе одинаковых адресов')
    def test_picker_same_addresses(self, driver):
        '''
        В тесте устанавливается маршрут, после чего проверяется текст в блоке выбора маршрута.
        '''
        main = MainPage(driver)
        main.set_route(RouteData.FROM, RouteData.FROM)

        picker = PickerPage(driver)
        text = picker.get_picker_text()
        duration = picker.get_picker_duration()

        assert text == SameAddresses.TEXT
        assert duration == SameAddresses.DURATION