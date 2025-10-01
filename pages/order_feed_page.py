import allure

from locators.order_feed_page_locators import OrderFeedPageLocators as OrderLoc
from pages.base_page import BasePage


class OrderFeedPage(BasePage):

    @allure.step('Получаем список элементов страницы с данными со счетчиков "Выполнено за всё время" и "Выполнено за сегодня"')
    def get_counters_data(self):
        elements = self.wait_for_all_elements_visibility(OrderLoc.ORDER_COUNTERS)
        return elements

    @allure.step('Получаем данные со счетчиков "Выполнено за всё время" и "Выполнено за сегодня"')
    def get_counters_value(self, data):
        elements = self.get_counters_data()
        return int(str(elements[data].text))

    @allure.step('Получаем номер заказа из раздела "В работе"')
    def get_order_number_in_work(self):
        return self.get_text(OrderLoc.ORDER_NUMBER_IN_WORK)

    @allure.step('Ожидаем появления надписи "Выполнено за все время"')
    def wait_for_total_all_time_title(self):
        return self.wait_for_element_visibility(OrderLoc.TOTAL_ALL_TIME_HEADER)
