import pytest

from pages.main_page import MainPage
from locators.main_page_locators import MainPageLocators


class TestMainPageQuestions:

    @pytest.mark.parametrize(
        'question_locator, answer_locator, expected_text',
        [
            (
                MainPageLocators.QUESTION_PRICE_AND_PAY,
                MainPageLocators.ANSWER_PRICE_AND_PAY,
                'Сутки — 400 рублей'
            ),
            (
                MainPageLocators.QUESTION_MULTIPLE_ITEMS,
                MainPageLocators.ANSWER_MULTIPLE_ITEMS,
                'один заказ — один самокат'
            ),
            (
                MainPageLocators.QUESTION_ORDER_TIME_CALC,
                MainPageLocators.ANSWER_ORDER_TIME_CALC,
                'суточная аренда закончится'
            ),
            (
                MainPageLocators.QUESTION_ORDER_TODAY,
                MainPageLocators.ANSWER_ORDER_TODAY,
                'Только начиная с завтрашнего дня'
            ),
            (
                MainPageLocators.QUESTION_CONTINUE_OR_RETURN,
                MainPageLocators.ANSWER_CONTINUE_OR_RETURN,
                'позвонить в поддержку'
            ),
            (
                MainPageLocators.QUESTION_CHARGER,
                MainPageLocators.ANSWER_CHARGER,
                'Зарядка не понадобится'
            ),
            (
                MainPageLocators.QUESTION_CANCEL_ORDER,
                MainPageLocators.ANSWER_CANCEL_ORDER,
                'Да, пока самокат не привезли'
            ),
            (
                MainPageLocators.QUESTION_DELIVERY_COVERAGE,
                MainPageLocators.ANSWER_DELIVERY_COVERAGE,
                'Московской области'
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