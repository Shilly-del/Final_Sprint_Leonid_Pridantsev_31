import allure
import pytest

from seleniumwire import webdriver
from constants import Url, RouteData
from pages import MainPage, PickerPage, TaxiPage

from helpers.fetch_interceptor import FetchInterceptor


@pytest.fixture
def driver():
    with allure.step("Инициализируем драйвер"):
        driver = webdriver.Chrome()
    with allure.step("Открываем стартовую страницу"):   
        driver.get(Url.BASE)
    yield driver
    with allure.step("Закрываем браузер"):
        driver.quit()

@pytest.fixture(scope="class")
def taxi():
    with allure.step("Инициализируем драйвер"):
        driver = webdriver.Chrome()
    with allure.step("Открываем стартовую страницу"):   
        driver.get(Url.BASE)
    with allure.step('Устанавливаем маршрут, нажимаем "Вызвать такси"'):   
        main = MainPage(driver)
        main.set_route(RouteData.FROM, RouteData.TO)
        picker = PickerPage(driver)
        picker.click_call_taxi()
        taxi = TaxiPage(driver)
        taxi.wait_load()
    yield taxi
    with allure.step("Закрываем браузер"):
        driver.quit()

@pytest.fixture()
def inter(driver):
    FetchInterceptor.inject(driver)
    return driver


