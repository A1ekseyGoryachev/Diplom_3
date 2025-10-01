from selenium.webdriver.common.by import By


class MainPageLocators:

    CONSTRUCTOR_TITLE = (By.LINK_TEXT, "Конструктор")  # Надпись "Конструктор" в хедере главной страницы
    LOGIN_BUTTON = (By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]")  # Кнопка "Войти в аккаунт" на главной странице
    ORDER_FEED_TITLE =  (By.LINK_TEXT, "Лента Заказов")  # Надпись "Лента заказов" в хедере главной страницы
    OVERLAY = (By.XPATH, ".//div[contains(@class, 'Modal_modal_overlay__x2ZCr')]") # Локатор оверлея при загрузке главной страницы
    PLACE_AN_ORDER_BUTTON = (By.XPATH, "//button[contains(text(), 'Оформить заказ')]")  # Кнопка "Оформить заказ" на главной странице
