from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from data import data

class UrbanRoutesPage:
    from_field = (By.ID, 'from')
    to_field = (By.ID, 'to')
    request_taxi_button = (By.CSS_SELECTOR, '.button.round')
    comfort_icon = (By.XPATH, '//div[@class="tcard-title" and text()="Comfort"]')
    comfort_icon_assert = (By.CSS_SELECTOR, '.tcard.active .tcard-title')
    np_button = (By.XPATH, '//div[@class="np-text" and text()="Número de teléfono"]')
    phone_input = (By.ID, 'phone')
    next_button = (By.CSS_SELECTOR, '.button.full')
    code_input = (By.ID, "code")
    submit_button = (By.XPATH, '//button[@class="button full" and text()="Confirmar"]')
    np_button_filled = (By.CSS_SELECTOR, '.np-button.filled')
    payment_button = (By.CSS_SELECTOR, '.pp-button.filled')
    add_card = (By.XPATH, '//div[@class="pp-title" and text()="Agregar tarjeta"]')
    input_card_number = (By.ID, 'number')
    input_card_code = (By.CSS_SELECTOR, "div.card-code-input input#code")
    add_card_button = (By.XPATH, "//div[@class='pp-buttons']/button[text()='Agregar']")
    card_checkbox = (By.XPATH, "//div[@class='pp-title' and text()='Tarjeta']")
    close_button = (By.CSS_SELECTOR, "div.payment-picker.open .close-button.section-close")
    driver_message = (By.ID, "comment")
    blanket_switch = (By.XPATH, "//div[@class='r-sw-label' and text()='Manta y pañuelos']"
                                "/following-sibling::div[@class='r-sw']//div[@class='switch']")
    blanket_input = (By.XPATH, "//div[@class='r-sw']//input[@class='switch-input']")
    add_ice_cream_button = (By.XPATH, "//div[@class='r-counter-label' and text()='Helado']"
                                      "/following-sibling::div[@class='r-counter']//div[@class='counter-plus']")
    ice_cream_plus = (By.XPATH, "//div[@class='r-counter-label' and text()='Helado']"
                                "/following-sibling::div[@class='r-counter']//div[@class='counter-value']")
    order_taxi_button = (By.XPATH, "//span[@class='smart-button-main' and text()='Pedir un taxi']")
    search_car = (By.XPATH, "//div[@class='order-header-title' and text()='Buscar automóvil']")
    driver_name = (By.XPATH, "//div[contains(text(), 'driver.name')]")


    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 5)
        self.driver_wait = WebDriverWait(driver, 60)


    def get_from(self):
        return self.driver.find_element(*self.from_field).get_property('value')

    def get_to(self):
        return self.driver.find_element(*self.to_field).get_property('value')

    def get_request_taxi_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.request_taxi_button)
        )

    def get_comfort_icon(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.comfort_icon)
        )

    def get_comfort_icon_assert(self):
        return self.wait.until(
            EC.presence_of_element_located(self.comfort_icon_assert)
        )

    def get_np_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.np_button)
        )

    def get_phone_input(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.phone_input)
        )

    def get_next_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.next_button)
        )

    def get_code_input(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.code_input)
        )

    def get_submit_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.submit_button)
        )

    def get_np_button_filled(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.np_button_filled)
        )

    def get_payment_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.payment_button)
        )

    def get_add_card(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.add_card)
        )

    def get_input_card_number(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.input_card_number)
        )

    def get_input_card_code(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.input_card_code)
        )

    def get_add_card_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.add_card_button)
        )

    def get_card_checkbox(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.card_checkbox)
        )

    def get_close_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.close_button)
        )

    def get_driver_message(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.driver_message)
        ).get_property('value')

    def get_blanket_switch(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.blanket_switch)
        )

    def get_blanket_input(self):
        return self.driver.find_element(*self.blanket_input).is_selected()

    def get_add_ice_cream_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.add_ice_cream_button)
        )

    def get_ice_cream_plus(self):
        return self.driver.find_element(*self.ice_cream_plus).text

    def get_order_taxi_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.order_taxi_button)
        )

    def get_search_car(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.search_car)
        ).text

    def get_driver_name(self):
        return self.driver_wait.until(
            EC.visibility_of_element_located(self.driver_name)
        )


    def set_from(self, from_address):
        self.wait.until(
            EC.visibility_of_element_located(self.from_field)
        ).send_keys(from_address)

    def set_to(self, to_address):
        self.wait.until(
            EC.visibility_of_element_located(self.to_field)
        ).send_keys(to_address)

    def set_route(self, address_from, address_to):
        self.set_from(address_from)
        self.set_to(address_to)

    def set_phone_input(self,):
        self.wait.until(
            EC.element_to_be_clickable(self.phone_input)
        ).send_keys(data.phone_number)

    def set_code_input(self, code):
        self.wait.until(
            EC.element_to_be_clickable(self.code_input)
        ).send_keys(code)

    def set_input_card_number(self):
        self.wait.until(
            EC.element_to_be_clickable(self.input_card_number)
        ).send_keys(data.card_number)

    def set_input_card_code(self,):
        self.wait.until(
            EC.element_to_be_clickable(self.input_card_code)
        ).send_keys(data.card_code)

    def set_driver_message(self):
        self.wait.until(
            EC.visibility_of_element_located(self.driver_message)
        ).send_keys(data.message_for_driver)


    def click_request_taxi_button(self):
        self.get_request_taxi_button().click()

    def click_comfort_icon(self):
        self.get_comfort_icon().click()

    def click_set_np_button(self):
        self.get_np_button().click()

    def click_phone_input(self):
        self.get_phone_input().click()

    def click_next_button(self):
        self.get_next_button().click()

    def click_code_input(self):
        self.get_code_input().click()

    def click_submit_button(self):
        self.get_submit_button().click()

    def click_payment_button(self):
        self.get_payment_button().click()

    def click_add_card(self):
        self.get_add_card().click()

    def click_input_card_number(self):
        self.get_input_card_number().click()

    def click_add_card_button(self):
        self.get_add_card_button().click()

    def click_close_button(self):
        self.get_close_button().click()

    def click_blanket_switch(self):
        self.get_blanket_switch().click()

    def click_add_ice_cream_button(self):
        for _ in range(2):
            self.get_add_ice_cream_button().click()

    def click_order_taxi_button(self):
        self.get_order_taxi_button().click()