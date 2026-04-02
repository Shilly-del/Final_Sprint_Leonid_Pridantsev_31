import allure
import pytest

from constants import RouteData
from pages import MainPage, PickerPage


class TestOrderPreparation:

    @allure.title('Проверка переключения на маршрут "Оптимальный"')
    @pytest.mark.xfail(reason='Пересчёта времени на данном маршруте не будет, так как'
    'оно одинаково для обоих типов маршрутов.')
    def test_quick_opt(self, driver):
        '''
        В тесте устанавливается маршрут, после чего проверяется, что при переключении 
        между видами маршрута c быстрого на оптимальный происходит смена активного таба и 
        пересчет времени и стоимости маршрута.

        Тест падает по маршруту, указанному в задании, но сработает, если заменить
        маршрут, например, на Усачева, 3 - Зубовский бульвар, 37.
        '''
        main = MainPage(driver)
        main.set_route(RouteData.FROM, RouteData.TO)
        
        picker = PickerPage(driver)
        text_before = picker.get_picker_text()
        duration_before = picker.get_picker_duration()
        picker.click_opt()
        text_after = picker.get_picker_text()
        duration_after = picker.get_picker_duration()

        assert picker.is_opt_active()
        assert text_before != text_after, f'Для тарифа "Быстрый:" {text_before}, для тарифа "Оптимальный:" {text_after}'
        assert duration_before != duration_after, f'Для тарифа "Быстрый:" {duration_before}, для тарифа "Оптимальный:" {duration_after}'

    @allure.title('Проверка переключения с маршрута "Оптимальный" на "Быстрый')
    @pytest.mark.xfail(reason='Пересчёта времени на данном маршруте не будет, так как'
    'оно одинаково для обоих типов маршрутов.')
    def test_opt_quick(self, driver):
        '''
        В тесте устанавливается маршрут, после чего проверяется, что при переключении 
        между видами маршрута c оптимального на быстрый происходит смена активного таба и 
        пересчет времени и стоимости маршрута.

        Тест падает по маршруту, указанному в задании, но сработает, если заменить
        маршрут, например, на Усачева, 3 - Зубовский бульвар, 37.
        '''
        main = MainPage(driver)
        main.set_route(RouteData.FROM, RouteData.TO)
        
        picker = PickerPage(driver)
        picker.click_opt()
        text_before = picker.get_picker_text()
        duration_before = picker.get_picker_duration()
        picker.click_quick()
        text_after = picker.get_picker_text()
        duration_after = picker.get_picker_duration()

        assert picker.is_quick_active()
        assert text_before != text_after, f'Для тарифа "Быстрый:" {text_before}, для тарифа "Оптимальный:" {text_after}'
        assert duration_before != duration_after, f'Для тарифа "Быстрый:" {duration_before}, для тарифа "Оптимальный:" {duration_after}'

    @allure.title('Проверка переключения на вид маршрута "Свой"')
    def test_own(self, driver):
        '''
        В тесте устанавливается маршрут, после чего проверяется, что при переключении 
        на вид маршрута "Свой" происходит смена активного таба и становятся активны
        типы передвижения: Машина, Пешком, Такси, Велосипед, Самокат, Драйв.
        '''
        main = MainPage(driver)
        main.set_route(RouteData.FROM, RouteData.TO)
        
        picker = PickerPage(driver)
        picker.click_own()
        disable = picker.check_types_disable_name()
 
        assert picker.is_own_active()
        assert len(disable) == 0, f'Неактивные типы передвижения {disable}'

    @allure.title('Проверка, что при выборе маршрута "Быстрый" активна кнопка "Вызвать такси"')
    def test_call_taxi(self, driver):
        '''
        В тесте устанавливается маршрут, после чего проверяется, что при выборе маршрута "Быстрый" 
        активна кнопка "Вызывать такси".
        '''
        main = MainPage(driver)
        main.set_route(RouteData.FROM, RouteData.TO)
        
        picker = PickerPage(driver)
 
        assert picker.is_call_taxi_active()

    @allure.title('Проверка, что при выборе маршрута "Свой" и типа передвижения "Драйв"'
    'активна кнопка "Забронировать"')
    def test_own_drive_book(self, driver):
        '''
        В тесте устанавливается маршрут, выбирается маршрут "Свой" 
        и тип передвижения "Драйв", после чего проверяется, что активна кнопка "Забронировать".
        '''
        main = MainPage(driver)
        main.set_route(RouteData.FROM, RouteData.TO)
        
        picker = PickerPage(driver)
        picker.wait_load()
        picker.click_own()
        picker.wait_load_own()
        picker.click_drive()

        assert picker.is_drive_active()
