import allure

from config import MAIN_PAGE_URL
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):

    @allure.step("Открыть главную страницу")
    def go_to_main_page(self):
        self.open_page(MAIN_PAGE_URL)

    @allure.step("Кликнуть по кнопке заказа в хедере")
    def click_header_order_button(self):
        self.click_element(MainPageLocators.HEADER_ORDER_BUTTON)

    @allure.step("Кликнуть по кнопке заказа внизу страницы")
    def click_main_order_button(self):
        self.click_element(MainPageLocators.MAIN_ORDER_BUTTON)

    @allure.step("Кликнуть по вопросу в FAQ")
    def click_question(self, question_locator):
        self.click_element(question_locator)

    @allure.step("Получить текст ответа в FAQ")
    def get_answer_text(self, answer_locator):
        return self.get_text(answer_locator)

    @allure.step("Кликнуть по кнопке заказа")
    def click_order_button(self, locator):
        self.click_element(locator)
