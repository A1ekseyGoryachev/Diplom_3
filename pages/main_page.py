import allure

from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators as MainLoc


class MainPage(BasePage):

    @allure.step('Нажимаем на надпись "Конструктор" на главной странице')
    def click_on_constructor_title(self):
        self.click_on_element(MainLoc.CONSTRUCTOR_TITLE)

    @allure.step('Кликаем надпись "Лента заказов"')
    def click_on_order_feed_title(self):
        self.click_on_element(MainLoc.ORDER_FEED_TITLE)

    @allure.step('Переходим на страницу авторизации пользователя')
    def go_to_login_page(self):
        self.click_on_element(MainLoc.LOGIN_BUTTON)

    @allure.step('Ожидаем появления кнопки "Войти в аккаунт"')
    def wait_for_login_button_visibility(self):
        return self.wait_for_element_visibility(MainLoc.LOGIN_BUTTON)

    @allure.step('Ожидаем загрузки главной страницы')
    def wait_for_main_page_loading(self):
        self.wait_for_element_invisibility(MainLoc.OVERLAY)

    @allure.step('Ожидаем появления кнопки "Оформить заказ"')
    def wait_for_order_button_visibility(self):
        self.wait_for_element_visibility(MainLoc.PLACE_AN_ORDER_BUTTON)
