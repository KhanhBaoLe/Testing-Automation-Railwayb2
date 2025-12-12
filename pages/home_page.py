from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By


class HomePage:

    NAV_BAR_LOGIN_LOCATOR = (By.LINK_TEXT, 'Login')
    WELCOME_MSG_LOCATOR = (By.CSS_SELECTOR, 'div.account strong')
    TIMETABLE_LINK = (By.LINK_TEXT, "Timetable")

    def __init__(self, webdriver: WebDriver):
        self.driver = webdriver

    def go_to_login_page(self):
        self.driver.find_element(*self.NAV_BAR_LOGIN_LOCATOR).click()

    def go_to_timetable_page(self):
        self.driver.find_element(*self.TIMETABLE_LINK).click()

    def get_welcome_msg(self) -> str:
        return self.driver.find_element(*self.WELCOME_MSG_LOCATOR).text