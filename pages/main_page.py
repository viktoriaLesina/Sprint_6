from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from locators.main_page_locators import MainPageLocators
from config import MAIN_PAGE_URL

class MainPage:
    def __init__(self,driver):
        self.driver = driver

    def go_to_main_page(self):
        self.driver.get(MAIN_PAGE_URL)

    def wait_for_visibility(self, locator):
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(locator)
        )

    def click_header_order_button(self):
        self.driver.find_element(*MainPageLocators.HEADER_ORDER_BUTTON).click()

    def click_main_order_button(self):
        self.driver.find_element(*MainPageLocators.MAIN_ORDER_BUTTON).click()

    def scroll_to_element(self, locator):
        element = self.driver.find_element(*locator)

        self.driver.execute_script(
            "arguments[0].scrollIntoView();",
            element
        )
    def click_question(self, question_locator):
        self.driver.find_element(*question_locator).click()

    def get_answer_text(self, answer_locator):
        return self.driver.find_element(*answer_locator).text

    def click_order_button(self, locator):
        self.driver.find_element(*locator).click()