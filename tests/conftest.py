import pytest

from curl import Url
from data import KeyWords
from helper_methods import HelperMethods
from generators import UserData
from pages.login_page import LoginPage
from pages.main_page import MainPage
from selenium import webdriver


# Фикстура для открытия окна веб-браузера
@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    if request.param == "chrome":
        driver = webdriver.Chrome()
        driver.set_window_size(1920, 1080)
        driver.get(Url.BASE_URL)
    elif request.param == "firefox":
        driver = webdriver.Firefox()
        driver.set_window_size(1920, 1080)
        driver.get(Url.BASE_URL)
    yield driver
    driver.quit()

# Создаем пользователя и сохраняем его данные для удаления после завершения тестов
@pytest.fixture
def generate_user():
    # Генерируем email, пароль и имя нового пользователя
    user_data = UserData.generate_new_user_data()
    # Отправляем запрос на создание уникального пользователя через API
    response = HelperMethods.register_new_user(user_data)
    # Получаем тело ответа в формате словаря
    response_dict = response.json()
    # Получаем авторизационный токен
    access_token = response_dict[KeyWords.ACCESS_TOKEN]
    # Возвращаем данные пользователя
    yield user_data
    # Удаляем созданного пользователя после завершения теста
    HelperMethods.delete_user(access_token)

# Авторизуемся под созданным новым пользователем на сайте
@pytest.fixture
def login_user(driver, generate_user):
    # Получаем данные зарегестрированного пользователя
    email = generate_user[KeyWords.EMAIL]
    password = generate_user[KeyWords.PASSWORD]
    # Открываем главную страницу веб-приложения
    main_page = MainPage(driver)
    main_page.wait_for_main_page_loading()
    # Переходим на страницу авторизации пользователя
    main_page.go_to_login_page()
    # Вводим email и пароль созданного пользователя
    login_page = LoginPage(driver)
    login_page.enter_user_data(email, password)
    # Нажимаем на кнопку "Войти"
    login_page.click_on_enter_button()
    # Ожидаем появления кнопки "Оформить заказ" на главной странице
    main_page.wait_for_order_button_visibility()
    return driver
