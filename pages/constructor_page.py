import allure

from locators.constructor_page_locators import  ConstructorPageLocators as ConstrLoc
from locators.main_page_locators import MainPageLocators as MainLoc
from pages.base_page import BasePage


class ConstructorPage(BasePage):

    @allure.step('Кликаем по "Флюоресцентной булке"')
    def click_on_fluorescent_bun(self):
        self.click_on_element(ConstrLoc.FLUORESCENT_BUN)

    @allure.step('Нажать на кнопку "Оформить заказ"')
    def click_on_order_button(self):
        self.click_on_element(MainLoc.PLACE_AN_ORDER_BUTTON)

    @allure.step('Нажать на крестик для закрытия модального окна с деталями заказа')
    def click_order_details_cross(self):
        self.click_on_element(ConstrLoc.CROSS_TO_CLOSE_THE_WINDOW)

    @allure.step('Кликаем на крестик закрытия окна с деталями ингредиента')
    def click_ingredient_window_cross(self):
        self.click_on_element(ConstrLoc.CROSS_TO_CLOSE_THE_WINDOW)

    @allure.step('Перетаскиваем "флюоресцентную булку" в конструктор бургера')
    def drag_and_drop_fluorescent_bun(self):
        source = self.wait_for_element_visibility(ConstrLoc.FLUORESCENT_BUN)
        target = self.wait_for_element_visibility(ConstrLoc.BUN_CONSTRUCTOR)
        self.drag_and_drop_element(source, target)

    @allure.step('Получаем счетчик булочек')
    def get_buns_counter(self):
        counter = self.get_text(ConstrLoc.INGREDIENT_COUNTER)
        counter = int(counter)
        return counter

    @allure.step('Получить номер заказа')
    def get_order_number(self):
        return self.wait_for_element_visibility(ConstrLoc.ORDER_NUMBER).text
    
    @allure.step('Ожидаем появления модального окна с деталями ингредиента')
    def wait_for_ingredient_window(self):
        return self.wait_for_element_visibility(ConstrLoc.INGREDIENT_WINDOW_HEADING)

    @allure.step('Дождаться, когда исчезнет анимации в модальном окне с деталями заказа')
    def wait_till_loading_animation_ends(self):
        self.wait_for_element_invisibility(ConstrLoc.ANIMATION_IN_THE_ORDERS_WINDOW)

    @allure.step('Ожидаем появления модального окна с деталями заказа')
    def wait_for_order_details_window(self):
        return self.wait_for_element_visibility(ConstrLoc.ORDER_DETAILS_WINDOW)

    @allure.step('Ожидаем исчезновения надписи "Детали ингредиента"')
    def wait_for_ingredient_window_is_closed(self):
        return self.wait_for_element_invisibility(ConstrLoc.INGREDIENT_WINDOW_HEADING)
