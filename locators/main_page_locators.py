from selenium.webdriver.common.by import By

class MainPageLocators:

    LOGO_LINK_YANDEX = (By.XPATH, "//a[@href='//ya.ru']")
    LOGO_LINK_SAMOKAT = (By.XPATH, "//a[@href='/']")
# кнопка заказать в хедере
    HEADER_ORDER_BUTTON = (
    By.XPATH, "//div[contains(@class, 'Header_Nav')]//button[normalize-space()='Заказать']"
)
# кнопка заказать под роадмапой
    MAIN_ORDER_BUTTON = (
    By.XPATH, "//div[contains(@class, 'Home_FinishButton')]//button[normalize-space()='Заказать']"
)

# раздел Вопросы о важном
    QUESTION_ACCORDION = (By.XPATH, "//div[@data-accordion-component='Accordion']")
# вопрос Сколько это стоит? И как оплатить?
    QUESTION_PRICE_AND_PAY = (
    By.XPATH,
    "//div[contains(@class, 'accordion__button') and normalize-space()='Сколько это стоит? И как оплатить?']"
)
    ANSWER_PRICE_AND_PAY = (
    By.XPATH,
    "//div[contains(@class, 'accordion__panel') and contains(., 'Сутки — 400 рублей')]"
)
# вопрос Хочу сразу несколько самокатов! Так можно?

    QUESTION_MULTIPLE_ITEMS = (
    By.XPATH,
    "//div[contains(@class, 'accordion__button') and normalize-space()='Хочу сразу несколько самокатов! Так можно?']"
)

    ANSWER_MULTIPLE_ITEMS = (
    By.XPATH,
    "//div[contains(@class, 'accordion__panel') and contains(., 'один заказ — один самокат')]"
)

# вопрос Как рассчитывается время аренды?
    QUESTION_ORDER_TIME_CALC = (
    By.XPATH,
    "//div[contains(@class, 'accordion__button') and normalize-space()='Как рассчитывается время аренды?']"
)

    ANSWER_ORDER_TIME_CALC = (
    By.XPATH,
    "//div[contains(@class, 'accordion__panel') and contains(., 'суточная аренда закончится')]"
)

# вопрос Можно ли заказать самокат прямо на сегодня?

    QUESTION_ORDER_TODAY = (
    By.XPATH,
    "//div[contains(@class, 'accordion__button') and normalize-space()='Можно ли заказать самокат прямо на сегодня?']"
)

    ANSWER_ORDER_TODAY = (
    By.XPATH,
    "//div[contains(@class, 'accordion__panel') and contains(., 'Только начиная с завтрашнего дня')]"
)

# вопрос Можно ли продлить заказ или вернуть самокат раньше?
    QUESTION_CONTINUE_OR_RETURN = (
    By.XPATH,
    "//div[contains(@class, 'accordion__button') and normalize-space()='Можно ли продлить заказ или вернуть самокат раньше?']"
)
    ANSWER_CONTINUE_OR_RETURN = (
    By.XPATH,
    "//div[contains(@class, 'accordion__panel') and contains(., 'позвонить в поддержку по красивому номеру 1010')]"
)

# вопрос Вы привозите зарядку вместе с самокатом?
    QUESTION_CHARGER = (
        By.XPATH,
        "//div[contains(@class, 'accordion__button') and normalize-space()='Вы привозите зарядку вместе с самокатом?']"
    )
    ANSWER_CHARGER = (
    By.XPATH,
    "//div[contains(@class, 'accordion__panel') and contains(., 'Зарядка не понадобится')]"
)

# вопрос Можно ли отменить заказ?
    QUESTION_CANCEL_ORDER = (
    By.XPATH,
    "//div[contains(@class, 'accordion__button') and normalize-space()='Можно ли отменить заказ?']"
)

    ANSWER_CANCEL_ORDER = (
    By.XPATH,
    "//div[contains(@class, 'accordion__panel') and contains(., 'Да, пока самокат не привезли.')]"
)

# вопрос Я живу за МКАДом, привезёте?
    QUESTION_DELIVERY_COVERAGE = (
        By.XPATH,
        "//div[contains(@class, 'accordion__button') and contains(., 'Я жизу за МКАДом')]"
    )
    ANSWER_DELIVERY_COVERAGE = (
    By.XPATH,
    "//div[contains(@class, 'accordion__panel') and contains(., 'Московской области')]"
)

