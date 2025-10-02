import allure

from curl import Url
from pages.constructor_page import ConstructorPage
from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage


class TestBasicFunctionality:

    @allure.title('Проверяем переход по клику на раздел "Конструктор"')
    def test_transition_to_constructor_section(self, driver):
        with allure.step('Ожидаем загрузки главной страницы сайта и кликаем по надписи "Лента заказов" в заголовке страницы'):
            main_page = MainPage(driver)
            main_page.wait_for_main_page_loading()
            main_page.click_on_order_feed_title()
        with allure.step('Кликаем по надписи "Конструктор" в заголовке страницы"'):
            main_page.click_on_constructor_title()
        with allure.step('Ожидаем перехода на вкладку "Конструктор" и отображения кнопки "Войти в аккаунт"'):
            main_page.wait_for_login_button_visibility()
        with allure.step('Проверяем, что текущий Url совпадает с Url главной страницы'):
            assert main_page.get_current_url() == Url.BASE_URL+'/', f'Текущий Url не совпадает с Url главной страницы'


    @allure.title('Проверяем переход по клику на раздел "Лента заказов"')
    def test_transition_to_order_feed_section(self, driver):
        with allure.step('Ожидаем загрузки сайта и кликаем по надписи "Лента заказов" в заголовке страницы'):
            main_page = MainPage(driver)
            main_page.wait_for_main_page_loading()
            main_page.click_on_order_feed_title()
        with allure.step('Ожидаем перехода на вкладку "Лента заказов" и отображения надписи "Выполнено за все время"'):
            order_feed_page = OrderFeedPage(driver)
            order_feed_page.wait_for_total_all_time_title()
        with allure.step('Проверяем, что текущий Url совпадает с Url страницы "Лента заказов"'):
            assert order_feed_page.get_current_url() == Url.BASE_URL+Url.ORDER_FEED_PAGE, f'Текущий Url не совпадает с Url страницы ленты заказов'


    @allure.title('Проверяем, что при нажатии на ингредиент появляется всплывающее окно с деталями ингредиента')
    def test_open_ingredient_window(self, driver):
        with allure.step('Ожидаем загрузки сайта'):
            main_page = MainPage(driver)
            main_page.wait_for_main_page_loading()
        with allure.step('Кликаем на "Флюоресцентную булку"'):
            constructor_page = ConstructorPage(driver)
            constructor_page.click_on_fluorescent_bun()
            assert constructor_page.wait_for_ingredient_window(), f'Окно с деталями ингредиента не открывается'


    @allure.title('Проверяем, что всплывающее окно с деталями ингредиента закрывается кликом по крестику')
    def test_ingredient_window_is_closed_by_click_on_cross(self, driver):
        with allure.step('Ожидаем загрузки сайта'):
            main_page = MainPage(driver)
            main_page.wait_for_main_page_loading()
        with allure.step('Кликаем на "Флюоресцентную булку"'):
            constructor_page = ConstructorPage(driver)
            constructor_page.click_on_fluorescent_bun()
        with allure.step('Дожидаемся открытия модального окна с деталями ингредиента'):
            constructor_page.wait_for_ingredient_window()
        with allure.step('Кликаем на крестик'):
            constructor_page.click_ingredient_window_cross()
        with allure.step('Дожидаемся закрытия модального окна с деталями ингредиента'):
            constructor_page.wait_for_ingredient_window_is_closed()
        with allure.step('Проверяем, что модальное окно с деталями ингредиента закрылось'):
            assert main_page.wait_for_login_button_visibility, f'Модальное окно с ингредентами не закрылось'


    @allure.title('Проверяем, что при добавлении ингредиента в заказ счётчик этого ингредиента увеличивается.')
    def test_ingredient_counter_is_rising(self, driver):
        with allure.step('Ожидаем загрузки сайта'):
            main_page = MainPage(driver)
            main_page.wait_for_main_page_loading()
        with allure.step('Получаем значение счётчика до добавления ингредиента'):
            constructor_page = ConstructorPage(driver)
            counter_before = constructor_page.get_buns_counter()
        with allure.step('Перетаскиваем "Флюоресцентную булку" из меню в конструктор бургера'):
            constructor_page.drag_and_drop_fluorescent_bun()
        with allure.step('Получаем значение счётчика после добавления ингредиента'):
            counter_after = constructor_page.get_buns_counter()
        with allure.step('Проверяем, что счетчик ингредиента увеличился'):
            assert counter_after > counter_before, f'Счетчик ингредиента после его перетаскивания в бургер не увеличился'
