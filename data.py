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