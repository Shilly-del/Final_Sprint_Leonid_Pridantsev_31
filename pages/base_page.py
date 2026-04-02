from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By


class BasePage():

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.wait_timeout = WebDriverWait(driver, 60)

    def open(self, url):
        return self.driver.get(url)

    def find_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_elements(self, locator):
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def click(self, locator):
        self.find_element(locator).click()

    def action_move(self, locator):
        element = self.find_element(locator)
        actions = ActionChains(self.driver)
        actions.move_to_element(element).perform()

    def action_click(self, locator):
        element = self.find_element(locator)
        actions = ActionChains(self.driver)
        actions.move_to_element(element).click().perform()

    def enter_text(self, locator, text):
        self.find_element(locator).send_keys(text)

    def wait_presence(self, locator):
        self.wait.until(EC.presence_of_element_located(locator))

    def wait_visibility(self, locator):
        self.wait.until(EC.visibility_of_element_located(locator))

    def wait_clickable(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator))

    def get_text(self, locator):
        return self.find_element(locator).text

    def get_parent(self, locator):
        element = self.find_element(locator)
        return element.find_element(By.XPATH, "..")

    def wait_time_set(self, locator):
        return self.wait_timeout.until(EC.presence_of_element_located(locator))

    def wait_staleness(self, locator):
        element = self.find_element(locator)
        return self.wait.until(EC.staleness_of(element))

    def check_url(self):
        return self.driver.current_url



