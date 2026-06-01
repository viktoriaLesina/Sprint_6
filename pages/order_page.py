from datetime import datetime, timedelta

import allure
from selenium.webdriver.common.keys import Keys

from locators.order_page_locators import OrderPageLocators
from pages.base_page import BasePage


class OrderPage(BasePage):

    @allure.step("Дождаться формы заказа")
    def wait_for_order_form(self):
        self.wait_for_visibility(OrderPageLocators.ORDER_FORM_TITLE)

    @allure.step("Дождаться успешного оформления заказа")
    def wait_for_success_order(self):
        self.wait_for_visibility(OrderPageLocators.SUCCESS_ORDER_TITLE)

    @allure.step("Заполнить имя")
    def set_name(self, name):
        self.fill_field(OrderPageLocators.NAME_FIELD, name)

    @allure.step("Заполнить фамилию")
    def set_surname(self, surname):
        self.fill_field(OrderPageLocators.SURNAME_FIELD, surname)

    @allure.step("Заполнить адрес")
    def set_address(self, address):
        self.fill_field(OrderPageLocators.ADDRESS_FIELD, address)

    @allure.step("Выбрать станцию метро")
    def select_metro_station(self, station_locator):
        self.click_element(OrderPageLocators.METRO_FIELD)
        self.wait_for_clickable(station_locator).click()

    @allure.step("Заполнить телефон")
    def set_phone(self, phone):
        self.fill_field(OrderPageLocators.PHONE_FIELD, phone)

    @allure.step("Кликнуть кнопку Далее")
    def click_next_button(self):
        self.click_element(OrderPageLocators.NEXT_BUTTON)

    @allure.step("Выбрать дату доставки")
    def set_delivery_date(self):
        date = (datetime.now() + timedelta(days=7)).strftime("%d.%m.%Y")
        date_field = self.find_element(OrderPageLocators.DATE_FIELD)
        date_field.send_keys(date)
        date_field.send_keys(Keys.ENTER)

    @allure.step("Выбрать срок аренды")
    def select_order_duration(self):
        self.wait_for_clickable(OrderPageLocators.ORDER_DURATION_FIELD).click()
        self.wait_for_clickable(OrderPageLocators.THREE_DAYS_DURATION).click()

    @allure.step("Выбрать цвет самоката")
    def select_scooter_color(self, color_locator):
        self.click_element(color_locator)

    @allure.step("Заполнить комментарий для курьера")
    def set_comment(self, comment):
        self.fill_field(OrderPageLocators.COMMENT_FIELD, comment)

    @allure.step("Кликнуть кнопку Заказать в форме заказа")
    def click_order_from_form_button(self):
        self.click_element(OrderPageLocators.ORDER_FROM_FORM_BUTTON)

    @allure.step("Подтвердить заказ")
    def click_confirm_button(self):
        self.wait_for_visibility(OrderPageLocators.CONFIRM_ORDER_MODAL)
        self.wait_for_clickable(OrderPageLocators.CONFIRM_BUTTON).click()

    @allure.step("Заполнить первую часть формы заказа")
    def fill_first_order_form(self, order_data):
        self.set_name(order_data["name"])
        self.set_surname(order_data["surname"])
        self.set_address(order_data["address"])
        self.select_metro_station(order_data["metro_station"])
        self.set_phone(order_data["phone"])
        self.click_next_button()

    @allure.step("Заполнить вторую часть формы заказа")
    def fill_second_order_form(self, order_data):
        self.set_delivery_date()
        self.select_order_duration()
        self.select_scooter_color(order_data["color"])
        self.set_comment(order_data["comment"])
        self.click_order_from_form_button()
        self.click_confirm_button()

    @allure.step("Проверить, что заказ оформлен")
    def is_success_order_displayed(self):
        return self.is_element_displayed(OrderPageLocators.SUCCESS_ORDER_TITLE)
