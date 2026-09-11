# Urban Routes — Automated Testing

Automated testing project for **Urban Routes**, developed with Python, Selenium WebDriver and pytest.

The project automates the main flow for requesting a taxi, applying different options and validating the expected behavior of the application.

## About the project

The purpose of this project is to validate the functionality of the Urban Routes taxi-ordering application through automated UI tests.

The automation follows the **Page Object Model (POM)** pattern, separating page locators and interactions from the test cases. This makes the test suite easier to maintain, read and extend.

The complete request flow includes:

* Setting the pickup and destination addresses.
* Selecting the Comfort tariff.
* Entering and confirming a phone number.
* Adding a credit card as a payment method.
* Sending a message to the driver.
* Requesting a blanket and tissues.
* Adding two ice creams.
* Requesting a taxi.
* Validating the taxi search modal.
* Waiting for and validating the assigned driver's information.

## Technologies

* **Python**
* **Selenium WebDriver**
* **pytest**
* **Chrome WebDriver**
* **Page Object Model (POM)**

## Project structure

```text
qa-project-Urban-Routes-es/
│
├── data/
│   └── data.py
│
├── pages/
│   └── urban_routes_page.py
│
├── test/
│   └── test_urban_routes.py
│
├── utils/
│   └── retrive_code.py
│
└── README.md
```

### `data/`

Contains the test data used by the automated tests, such as:

* Urban Routes URL
* Pickup address
* Destination address
* Phone number
* Credit card information
* Message for the driver

### `pages/`

Contains the `UrbanRoutesPage` class, which implements the Page Object Model.

This class contains:

* Element locators.
* Explicit waits.
* Methods for retrieving element values.
* Methods for entering information.
* Methods for interacting with buttons and controls.

### `test/`

Contains the automated test suite in `test_urban_routes.py`.

The tests validate individual functionalities as well as the complete taxi-ordering flow.

### `utils/`

Contains the utility function used to retrieve the phone confirmation code from the application's network logs.

## Automated test cases

### 1. Set route

Validates that the pickup and destination addresses are entered correctly.

**Validation:**

* Pickup address matches the expected value.
* Destination address matches the expected value.

### 2. Select Comfort tariff

Validates that the **Comfort** tariff can be selected successfully.

**Validation:**

* The selected tariff is displayed as `Comfort`.

### 3. Enter phone number

Validates the phone number confirmation flow.

The test:

1. Opens the phone number section.
2. Enters the phone number.
3. Requests the confirmation code.
4. Retrieves the code using the provided utility function.
5. Enters the confirmation code.
6. Confirms the phone number.

**Validation:**

* The phone number section displays the confirmed phone number.

### 4. Add payment method

Validates the process of adding a credit card.

The test:

1. Opens the payment section.
2. Selects "Add card".
3. Enters the card number.
4. Enters the CVV code.
5. Changes the focus from the CVV field.
6. Adds the card.
7. Closes the payment window.

**Validation:**

* The payment method is displayed as `Tarjeta`.

### 5. Add driver message

Validates that a message can be entered for the driver.

**Validation:**

* The entered message matches the expected test data.

### 6. Request blanket and tissues

Validates the additional service for a blanket and tissues.

**Validation:**

* The corresponding switch is enabled.

### 7. Add two ice creams

Validates that two ice creams can be added to the order.

**Validation:**

* The counter displays `2`.

### 8. Request a taxi

Validates the complete taxi-ordering flow.

The test combines the main functionalities:

1. Set route.
2. Select Comfort.
3. Confirm phone number.
4. Add a credit card.
5. Add a message for the driver.
6. Request the taxi.

**Validation:**

* The `Buscar automóvil` taxi-search modal is displayed.

### 9. Validate driver information

Validates the next stage of the taxi-ordering process after the search begins.

The test waits for the driver information to become available.

**Validation:**

* Driver information is displayed in the modal.

This test demonstrates the use of an extended explicit wait for asynchronous application behavior.

## Test architecture

The project uses the **Page Object Model** pattern.

The `UrbanRoutesPage` class encapsulates the interaction with the application, while `TestUrbanRoutes` contains the test scenarios.

For example:

```python
self.routes_page.click_comfort_icon()
```

The test does not need to know the CSS selector or XPath used by the button. That implementation detail is handled inside the page object.

This separation improves:

* Maintainability.
* Readability.
* Reusability.
* Scalability of the test suite.

## Explicit waits

The project uses Selenium's `WebDriverWait` and expected conditions instead of relying exclusively on fixed delays.

Examples include:

```python
EC.element_to_be_clickable()
EC.visibility_of_element_located()
EC.presence_of_element_located()
```

A longer wait is also configured for the driver information because this part of the application depends on asynchronous behavior:

```python
self.driver_wait = WebDriverWait(driver, 60)
```

## Phone verification

Urban Routes requires a confirmation code when adding a phone number.

The project uses the provided `retrieve_phone_code()` utility to obtain this code from the application's performance/network logs.

This allows the automated test to complete the phone verification flow without manually entering the confirmation code.

## Running the tests

The tests can be executed directly from **PyCharm** using the pytest test runner.

Open the project in PyCharm and run the test file:

```text
test/test_urban_routes.py
```

Individual tests can also be executed separately from the PyCharm test runner.

## Skills demonstrated

This project demonstrates practical experience with:

* UI test automation.
* Python.
* Selenium WebDriver.
* pytest.
* Page Object Model.
* XPath and CSS selectors.
* Explicit waits.
* Handling dynamic web elements.
* Form interaction.
* Modal windows.
* Network/performance log interaction.
* Test assertions.
* End-to-end testing.
* Structuring automated test projects.

## Project objective

The project demonstrates how automated UI tests can be used to validate a real-world user flow from the initial configuration of a taxi ride through the taxi request and driver assignment stages.

The focus is on creating maintainable automated tests that verify both individual features and the complete end-to-end workflow.
