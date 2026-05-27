from datetime import datetime, timedelta

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.keys import Keys
from locators.order_page_locators import OrderPageLocators


class OrderPage:
    def __init__(self, driver):
        self.driver = driver

    def wait_for_order_form(self):
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(OrderPageLocators.ORDER_FORM_TITLE)
        )

    def wait_for_success_order(self):
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(OrderPageLocators.SUCCESS_ORDER_TITLE)
        )

    def set_name(self, name):
        self.driver.find_element(*OrderPageLocators.NAME_FIELD).send_keys(name)

    def set_surname(self, surname):
        self.driver.find_element(*OrderPageLocators.SURNAME_FIELD).send_keys(surname)

    def set_address(self, address):
        self.driver.find_element(*OrderPageLocators.ADDRESS_FIELD).send_keys(address)

    def select_metro_station(self, station_locator):
        self.driver.find_element(*OrderPageLocators.METRO_FIELD).click()

        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(station_locator)
        ).click()

    def set_phone(self, phone):
        self.driver.find_element(*OrderPageLocators.PHONE_FIELD).send_keys(phone)

    def click_next_button(self):
        self.driver.find_element(*OrderPageLocators.NEXT_BUTTON).click()

    def set_delivery_date(self):
        date = (
                datetime.now() + timedelta(days=7)
        ).strftime("%d.%m.%Y")

        date_field = self.driver.find_element(
            *OrderPageLocators.DATE_FIELD
        )

        date_field.send_keys(date)
        date_field.send_keys(Keys.ENTER)

    def select_order_duration(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(
                OrderPageLocators.ORDER_DURATION_FIELD
            )
        ).click()

        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(
                OrderPageLocators.THREE_DAYS_DURATION
            )
        ).click()

    def select_scooter_color(self, color_locator):
        self.driver.find_element(*color_locator).click()

    def set_comment(self, comment):
        self.driver.find_element(*OrderPageLocators.COMMENT_FIELD).send_keys(comment)

    def click_order_from_form_button(self):
        self.driver.find_element(*OrderPageLocators.ORDER_FROM_FORM_BUTTON).click()

    def click_confirm_button(self):
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(OrderPageLocators.CONFIRM_ORDER_MODAL)
        )

        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(OrderPageLocators.CONFIRM_BUTTON)
        ).click()

    def fill_first_order_form(self, order_data):
        self.set_name(order_data["name"])
        self.set_surname(order_data["surname"])
        self.set_address(order_data["address"])
        self.select_metro_station(order_data["metro_station"])
        self.set_phone(order_data["phone"])
        self.click_next_button()

    def fill_second_order_form(self, order_data):
        self.set_delivery_date()
        self.select_order_duration()
        self.select_scooter_color(order_data["color"])
        self.set_comment(order_data["comment"])
        self.click_order_from_form_button()
        self.click_confirm_button()