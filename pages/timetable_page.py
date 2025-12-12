from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TimetablePage:

    
    HEADER = (By.CSS_SELECTOR, "div.page-header, h1")
    NAVBAR = (By.ID, "menu")
    FOOTER = (By.ID, "footer")
    
    CHECK_PRICE_LINKS = (By.PARTIAL_LINK_TEXT, "price")
    BOOK_TICKET_LINKS = (By.PARTIAL_LINK_TEXT, "book")

    ACTIVE_TAB = (By.XPATH, "//div[@id='menu']//a[contains(@href,'TrainTimeListPage')]")

    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # ===== TIM-001 =====
    def is_header_displayed(self):
        return self.driver.find_element(*self.HEADER).is_displayed()

    def is_navbar_displayed(self):
        return self.driver.find_element(*self.NAVBAR).is_displayed()

    def is_footer_displayed(self):
        return self.driver.find_element(*self.FOOTER).is_displayed()

    # ===== TIM-002 =====
    def get_check_price_buttons(self):
        return self.driver.find_elements(*self.CHECK_PRICE_LINKS)

    # ===== TIM-003 =====
    def click_first_check_price(self):
        buttons = self.get_check_price_buttons()
        if buttons:
            buttons[0].click()

    # ===== TIM-004 =====
    def get_active_tab_text(self):
        return self.driver.find_element(*self.ACTIVE_TAB).text

    # ===== TIM-005 =====
    def get_book_ticket_buttons(self):
        return self.driver.find_elements(*self.BOOK_TICKET_LINKS)

    def click_first_book_ticket(self):
        buttons = self.get_book_ticket_buttons()
        if buttons:
            buttons[0].click()
