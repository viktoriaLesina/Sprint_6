import pytest

from pages.main_page import MainPage
from pages.order_page import OrderPage
from locators.main_page_locators import MainPageLocators
from locators.order_page_locators import OrderPageLocators
from data import FIRST_ORDER_DATA, SECOND_ORDER_DATA
import pytest

from pages.main_page import MainPage
from pages.order_page import OrderPage
from locators.main_page_locators import MainPageLocators
from data import FIRST_ORDER_DATA, SECOND_ORDER_DATA


class TestOrderPage:

    @pytest.mark.parametrize(
        "order_button, order_data",
        [
            (MainPageLocators.HEADER_ORDER_BUTTON, FIRST_ORDER_DATA),
            (MainPageLocators.MAIN_ORDER_BUTTON, SECOND_ORDER_DATA),
        ]
    )
    def test_successful_order(self, driver, order_button, order_data):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        main_page.go_to_main_page()

        if order_button == MainPageLocators.MAIN_ORDER_BUTTON:
            main_page.scroll_to_element(order_button)

        main_page.click_order_button(order_button)

        order_page.wait_for_order_form()
        order_page.fill_first_order_form(order_data)
        order_page.fill_second_order_form(order_data)
        order_page.wait_for_success_order()

        assert order_page.driver.find_element(
            *OrderPageLocators.SUCCESS_ORDER_TITLE
        ).is_displayed()