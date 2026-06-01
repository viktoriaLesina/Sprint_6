from selenium.webdriver.common.by import By


class OrderPageLocators:
    # форма заказа Заголовок
    ORDER_FORM_TITLE = (
        By.XPATH,
        "//div[text()='Для кого самокат']"
    )
    # поле ввода Имя пользователя
    NAME_FIELD = (
        By.XPATH,
        "//input[contains(@placeholder, 'Имя')]"
    )
    # поле ввода Фамилия пользователя
    SURNAME_FIELD = (
        By.XPATH,
        "//input[contains(@placeholder, 'Фамилия')]"
    )
    # поле ввода Адрес пользователя
    ADDRESS_FIELD = (
        By.XPATH,
        "//input[contains(@placeholder, 'Адрес')]"
    )

    # поле Выбор станции метро
    METRO_FIELD = (
        By.XPATH, "//input[contains(@placeholder, 'Станция метро')]"
    )
    # велью в дропдауне метро - Станция метро Комсомольская
    KOMSOMOLSKAYA_STATION = (
        By.XPATH,
        "//div[text()='Комсомольская']"
    )
    # велью в дропдауне метро - Станция метро Черкизовская

    CHERKIZOVSKAYA_STATION = (
        By.XPATH,
        "//div[text()='Черкизовская']"
    )

    # поле ввода Номер телефона пользователя
    PHONE_FIELD = (
        By.XPATH,
        "//input[contains(@placeholder, 'Телефон')]"
    )
    NEXT_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Далее']"
    )

    # поле выбора даты Когда привезти самокат
    DATE_FIELD = (
        By.XPATH,
        "//input[contains(@placeholder, 'Когда привезти самокат')]"
    )
    # поле Срок аренды
    ORDER_DURATION_FIELD = (
        By.XPATH,
        "//div[contains(@class,'Dropdown-control')]"
    )
    # велью в поле Срок аренды
    THREE_DAYS_DURATION = (
        By.XPATH,
        "//div[text()='трое суток']"
    )
    # поле Цвет самоката
    COLOR_SECTION_FIELD = (
        By.XPATH,
        "//div[text()='Цвет самоката']"
    )
    # чекбоксы Цвет самоката
    BLACK_CHECKBOX = (
        By.ID,
        "black"
    )

    GREY_CHECKBOX = (
        By.ID,
        "grey"
    )
    # поле Комментарий для курьера
    COMMENT_FIELD = (
        By.XPATH,
        "//input[contains(@placeholder, 'Комментарий')]"
    )

    # кнопка Заказать из формы заказа
    ORDER_FROM_FORM_BUTTON = (
        By.XPATH,
        "//div[contains(@class,'Order_Buttons')]//button[normalize-space()='Заказать']"
    )

    # модальное окно подтверждения заказа
    CONFIRM_ORDER_MODAL = (
        By.XPATH,
        "//div[contains(text(),'Хотите оформить заказ?')]"
    )
    # кнопка "Да"
    CONFIRM_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Да']"
    )

    # модальное окно успешного оформления заказа
    SUCCESS_ORDER_TITLE = (
        By.XPATH,
        "//*[contains(text(),'Заказ оформлен')]"
    )


