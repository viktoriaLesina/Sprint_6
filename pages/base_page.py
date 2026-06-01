import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @allure.step("Открыть страницу")
    def open_page(self, url):
        self.driver.get(url)

    @allure.step("Найти элемент")
    def find_element(self, locator):
        return self.driver.find_element(*locator)

    @allure.step("Кликнуть по элементу")
    def click_element(self, locator):
        self.find_element(locator).click()

    @allure.step("Заполнить поле")
    def fill_field(self, locator, text):
        self.find_element(locator).send_keys(text)

    @allure.step("Дождаться видимости элемента")
    def wait_for_visibility(self, locator):
        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(locator)
        )

    @allure.step("Дождаться кликабельности элемента")
    def wait_for_clickable(self, locator):
        return WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(locator)
        )

    @allure.step("Проскроллить к элементу")
    def scroll_to_element(self, locator):
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    @allure.step("Получить текст элемента")
    def get_text(self, locator):
        return self.find_element(locator).text

    @allure.step("Проверить, что элемент отображается")
    def is_element_displayed(self, locator):
        return self.find_element(locator).is_displayed()
