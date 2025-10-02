import allure

from pages.base_page import BasePage
from locators.login_page_locators import LoginPageLocators as LoginLoc


class LoginPage(BasePage):

    @allure.step('Нажимаем на кнопку "Войти"')
    def click_on_enter_button(self):
        self.click_on_element(LoginLoc.ENTER_BUTTON)

    @allure.step('Вводим "email" и "пароль" для авторизации')
    def enter_user_data(self, email, password):
        # Кликаем по полю "email"
        self.click_on_element(LoginLoc.EMAIL)
        # Вводим email
        self.send_keys_to_input(LoginLoc.EMAIL, email)
        # Кликаем по полю "Пароль"
        self.click_on_element(LoginLoc.PASSWORD)
        # Вводим пароль
        self.send_keys_to_input(LoginLoc.PASSWORD, password)
