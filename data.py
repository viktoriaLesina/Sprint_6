from locators.order_page_locators import OrderPageLocators

FIRST_ORDER_DATA = {
    "name": "Анна",
    "surname": "Иванова",
    "address": "Москва, улица Ленина, дом 1",
    "metro_station": OrderPageLocators.KOMSOMOLSKAYA_STATION,
    "phone": "+79991234567",
    "color": OrderPageLocators.BLACK_CHECKBOX,
    "comment": "Позвонить за час"
}

SECOND_ORDER_DATA = {
    "name": "Петр",
    "surname": "Петров",
    "address": "Москва, улица Пушкина, дом 10",
    "metro_station": OrderPageLocators.CHERKIZOVSKAYA_STATION,
    "phone": "+79997654321",
    "color": OrderPageLocators.GREY_CHECKBOX,
    "comment": "Оставить у подъезда"
}

FAQ_PRICE_AND_PAY_TEXT = "Сутки — 400 рублей"
FAQ_MULTIPLE_ITEMS_TEXT = "один заказ — один самокат"
FAQ_ORDER_TIME_CALC_TEXT = "суточная аренда закончится"
FAQ_ORDER_TODAY_TEXT = "Только начиная с завтрашнего дня"
FAQ_CONTINUE_OR_RETURN_TEXT = "позвонить в поддержку"
FAQ_CHARGER_TEXT = "Зарядка не понадобится"
FAQ_CANCEL_ORDER_TEXT = "Да, пока самокат не привезли"
FAQ_DELIVERY_COVERAGE_TEXT = "Московской области"
