import pytest

from pages.main_page import MainPage
from locators.main_page_locators import MainPageLocators
from data import (
    FAQ_PRICE_AND_PAY_TEXT,
    FAQ_MULTIPLE_ITEMS_TEXT,
    FAQ_ORDER_TIME_CALC_TEXT,
    FAQ_ORDER_TODAY_TEXT,
    FAQ_CONTINUE_OR_RETURN_TEXT,
    FAQ_CHARGER_TEXT,
    FAQ_CANCEL_ORDER_TEXT,
    FAQ_DELIVERY_COVERAGE_TEXT,
)


class TestMainPageQuestions:

    @pytest.mark.parametrize(
        'question_locator, answer_locator, expected_text',
        [
            (
                    MainPageLocators.QUESTION_PRICE_AND_PAY,
                    MainPageLocators.ANSWER_PRICE_AND_PAY,
                    FAQ_PRICE_AND_PAY_TEXT
            ),
            (
                    MainPageLocators.QUESTION_MULTIPLE_ITEMS,
                    MainPageLocators.ANSWER_MULTIPLE_ITEMS,
                    FAQ_MULTIPLE_ITEMS_TEXT
            ),
            (
                    MainPageLocators.QUESTION_ORDER_TIME_CALC,
                    MainPageLocators.ANSWER_ORDER_TIME_CALC,
                    FAQ_ORDER_TIME_CALC_TEXT
            ),
            (
                    MainPageLocators.QUESTION_ORDER_TODAY,
                    MainPageLocators.ANSWER_ORDER_TODAY,
                    FAQ_ORDER_TODAY_TEXT
            ),
            (
                    MainPageLocators.QUESTION_CONTINUE_OR_RETURN,
                    MainPageLocators.ANSWER_CONTINUE_OR_RETURN,
                    FAQ_CONTINUE_OR_RETURN_TEXT
            ),
            (
                    MainPageLocators.QUESTION_CHARGER,
                    MainPageLocators.ANSWER_CHARGER,
                    FAQ_CHARGER_TEXT
            ),
            (
                    MainPageLocators.QUESTION_CANCEL_ORDER,
                    MainPageLocators.ANSWER_CANCEL_ORDER,
                    FAQ_CANCEL_ORDER_TEXT
            ),
            (
                    MainPageLocators.QUESTION_DELIVERY_COVERAGE,
                    MainPageLocators.ANSWER_DELIVERY_COVERAGE,
                    FAQ_DELIVERY_COVERAGE_TEXT
            ),
        ]
    )
    def test_question_opens_correct_answer(
            self,
            driver,
            question_locator,
            answer_locator,
            expected_text
    ):
        main_page = MainPage(driver)
        main_page.go_to_main_page()
        main_page.scroll_to_element(question_locator)
        main_page.click_question(question_locator)
        main_page.wait_for_visibility(answer_locator)

        actual_text = main_page.get_answer_text(answer_locator)

        assert expected_text in actual_text
