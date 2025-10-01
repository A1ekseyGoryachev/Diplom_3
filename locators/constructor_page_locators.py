from selenium.webdriver.common.by import By


class ConstructorPageLocators:

    
    ANIMATION_IN_THE_ORDERS_WINDOW = (By.XPATH, '//img[@src="./static/media/loading.89540200.svg"]') # Анимация в окне с деталями оформленного заказа
    BUN_CONSTRUCTOR = (By.XPATH, '//span[text()="Перетяните булочку сюда (верх)"]') # Конструктор для размещения булочки в бургере
    CROSS_TO_CLOSE_THE_WINDOW = (By.XPATH, '//section[contains(@class,"Modal_modal_opened")]//button') # Крестик для закрытия модальных окон "Детали ингредиента" и "Детали заказа"
    FLUORESCENT_BUN = (By.XPATH, '(//a[contains(@href,"/ingredient/")])') # Локатор флюоресцентной булки
    INGREDIENT_COUNTER = (By.XPATH, '(//a[contains(@href,"/ingredient/")])//p[contains(@class,"counter_counter__num")]') # Счётчик выбранного количества флюоресцентной булки
    INGREDIENT_WINDOW_HEADING = (By.XPATH, '//h2[contains(text(), "Детали ингредиента")]') # Заголовок модального окна "Детали ингредиента"
    ORDER_DETAILS_WINDOW = (By.XPATH, '//section[contains(@class,"Modal_modal_opened__3ISw4")]') # Окно с деталями оформленного заказа
    ORDER_NUMBER = (By.XPATH, '//h2[contains(@class,"Modal_modal__title_shadow")]') # Номер оформленного заказа в окне с деталями заказа
