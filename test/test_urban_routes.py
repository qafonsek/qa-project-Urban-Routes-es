from data import data
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from pages.urban_routes_page import UrbanRoutesPage

from utils.retrive_code import retrieve_phone_code


class TestUrbanRoutes:

    def setup_method(self):
        options = Options()
        options.set_capability("goog:loggingPrefs",{'performance':'ALL'})
        self.driver = webdriver.Chrome(service=Service(), options=options)
        self.driver.get(data.urban_routes_url)
        self.routes_page = UrbanRoutesPage(self.driver)

    def test_1_set_route(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        assert self.routes_page.get_from() == address_from
        assert self.routes_page.get_to() == address_to

    def test_2_select_comfort(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_icon()

        comfort_tariff = self.routes_page.get_comfort_icon_assert().text
        assert comfort_tariff == 'Comfort'

    def test_3_enter_phone_number(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_set_np_button()
        self.routes_page.set_phone_input()
        self.routes_page.click_next_button()
        code = retrieve_phone_code(self.driver)
        self.routes_page.set_code_input(code)
        self.routes_page.click_submit_button()
        assert self.routes_page.get_np_button_filled().text == data.phone_number

    def test_4_enter_payment_method(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_icon()
        self.routes_page.click_payment_button()
        self.routes_page.click_add_card()
        self.routes_page.set_input_card_number()
        self.routes_page.set_input_card_code()
        self.routes_page.click_input_card_number()
        self.routes_page.click_add_card_button()
        assert self.routes_page.get_card_checkbox().text == 'Tarjeta'
        self.routes_page.click_close_button()

    def test_5_driver_message(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.set_driver_message()
        assert self.routes_page.get_driver_message() == data.message_for_driver

    def test_6_blanket(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_icon()
        self.routes_page.click_blanket_switch()
        assert self.routes_page.get_blanket_input()

    def test_7_ice(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_icon()
        self.routes_page.click_add_ice_cream_button()
        assert self.routes_page.get_ice_cream_plus() == '2'

    def test_8_request_taxi(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_icon()
        self.routes_page.click_set_np_button()
        self.routes_page.set_phone_input()
        self.routes_page.click_next_button()
        code = retrieve_phone_code(self.driver)
        self.routes_page.set_code_input(code)
        self.routes_page.click_submit_button()
        self.routes_page.click_payment_button()
        self.routes_page.click_add_card()
        self.routes_page.set_input_card_number()
        self.routes_page.set_input_card_code()
        self.routes_page.click_input_card_number()
        self.routes_page.click_add_card_button()
        self.routes_page.click_close_button()
        self.routes_page.set_driver_message()
        self.routes_page.click_order_taxi_button()
        assert self.routes_page.get_search_car() == 'Buscar automóvil'

    def test_9_driver_name(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_icon()
        self.routes_page.click_set_np_button()
        self.routes_page.set_phone_input()
        self.routes_page.click_next_button()
        code = retrieve_phone_code(self.driver)
        self.routes_page.set_code_input(code)
        self.routes_page.click_submit_button()
        self.routes_page.click_payment_button()
        self.routes_page.click_add_card()
        self.routes_page.set_input_card_number()
        self.routes_page.set_input_card_code()
        self.routes_page.click_input_card_number()
        self.routes_page.click_add_card_button()
        self.routes_page.click_close_button()
        self.routes_page.set_driver_message()
        self.routes_page.click_order_taxi_button()
        driver_info_name = self.routes_page.get_driver_name()
        assert 'driver.name' in driver_info_name.text



    def teardown_method(self):
        self.driver.quit()