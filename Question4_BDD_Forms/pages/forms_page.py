from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.common.exceptions import TimeoutException

class FormsPage:
    PAGE_HEADING = (By.XPATH, "//h2[normalize-space()='Login & Registration Forms']")
    COOKIE_ACCEPT = (By.ID, "cookie-accept")
    FIELDS = {
        "login": {
            "username": (By.ID, "login-username"),
            "password": (By.ID, "login-password"),
        },
        "registration": {
            "first name": (By.ID, "reg-firstname"),
            "last name": (By.ID, "reg-lastname"),
            "email": (By.ID, "reg-email"),
            "country": (By.ID, "reg-country"),
        },
    }
    SUBMIT = {"login": (By.ID, "login-submit"), "registration": (By.ID, "register-submit")}
    FEEDBACK = {"login": (By.ID, "login-message"), "registration": (By.ID, "register-message")}
    PASSWORD_TOGGLE = (By.ID, "login-password-toggle")
    CLEAR = (By.ID, "register-clear")

    def __init__(self, driver, base_url, timeout=15):
        self.driver = driver
        self.base_url = base_url
        self.wait = WebDriverWait(driver, timeout)

    def open(self):
        self.driver.get(self.base_url)
        self.wait.until(EC.visibility_of_element_located(self.PAGE_HEADING))
        cookie = self.driver.find_elements(*self.COOKIE_ACCEPT)
        if cookie and cookie[0].is_displayed():
            cookie[0].click()

    def section_is_visible(self, title):
        locator = (By.XPATH, f"//h3[normalize-space()='{title}']")
        return self.wait.until(EC.visibility_of_element_located(locator)).is_displayed()

    @staticmethod
    def _normalize(value):
        return " ".join(value.strip().lower().replace("_", " ").replace("-", " ").split())

    def _field_locator(self, form, field):
        form_key, field_key = self._normalize(form), self._normalize(field)
        try:
            return self.FIELDS[form_key][field_key]
        except KeyError as exc:
            raise ValueError(f"Unsupported field {field!r} for form {form!r}") from exc

    def fill_form(self, form_name, values):
        form = self._normalize(form_name)
        for name, value in values.items():
            locator = self._field_locator(form, name)
            if self._normalize(name) == "country":
                Select(self.wait.until(EC.element_to_be_clickable(locator))).select_by_visible_text(
                    value or "Select country"
                )
            else:
                element = self.wait.until(EC.visibility_of_element_located(locator))
                element.clear()
                if value:
                    element.send_keys(value)

    def submit_form(self, form_name):
        form = self._normalize(form_name)
        self.wait.until(EC.element_to_be_clickable(self.SUBMIT[form])).click()

    def form_feedback(self, form_name):
        form = self._normalize(form_name)
        return self.wait.until(EC.visibility_of_element_located(self.FEEDBACK[form])).text.strip()

    def field_is_valid(self, form_name, field_name):
        element = self.wait.until(EC.presence_of_element_located(self._field_locator(form_name, field_name)))
        return self.driver.execute_script("return arguments[0].checkValidity()", element)

    def toggle_field_visibility(self, form_name, field_name):
        if (self._normalize(form_name), self._normalize(field_name)) != ("login", "password"):
            raise ValueError("Password visibility toggle is only supported for login password.")
        self.wait.until(EC.element_to_be_clickable(self.PASSWORD_TOGGLE)).click()

    def field_type(self, form_name, field_name):
        element = self.wait.until(EC.presence_of_element_located(self._field_locator(form_name, field_name)))
        return element.get_attribute("type")

    def clear_form(self, form_name):
        if self._normalize(form_name) != "registration":
            raise ValueError("Clear action is only supported for registration.")
        self.wait.until(EC.element_to_be_clickable(self.CLEAR)).click()

    def form_fields_are_empty(self, form_name):
        form = self._normalize(form_name)
        for field_name, locator in self.FIELDS[form].items():
            element = self.wait.until(EC.presence_of_element_located(locator))
            if field_name == "country":
                if Select(element).first_selected_option.text != "Select country":
                    return False
            elif element.get_attribute("value") != "":
                return False
        return True
