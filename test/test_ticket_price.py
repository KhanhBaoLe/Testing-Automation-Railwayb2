from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import unittest
import time
import sys
import os
from selenium.common.exceptions import NoSuchElementException

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from pages.home_page import HomePage
from pages.ticket_price_page import TicketPricePage

class TestTicketPrice(unittest.TestCase):
    
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.get("http://railwayb2.somee.com")
        self.ticket_price = TicketPricePage(self.driver)
        
    # PRI - 001
    def test_PRI_001_verify_ui(self):
        self.ticket_price.click_ticket_price_tab()
        self.assertTrue(self.ticket_price.is_header_displayed())
        self.assertTrue(self.ticket_price.is_footer_displayed())
        
    # PRI - 002
    def test_PRI_002_view_price_list(self):
        self.ticket_price.click_ticket_price_tab()
        self.assertTrue(self.ticket_price.is_price_table_displayed())
        
    # PRI - 003
    def test_PRI_003_check_price(self):
        self.ticket_price.click_ticket_price_tab()
        self.ticket_price.click_first_check_price()
        
        # Verify no 404 / black page
        self.assertNotIn("404", self.driver.page_source)
        self.assertTrue(self.ticket_price.is_fare_table_displayed())
        
    # PRI- 004
    def test_PRI_004_tab_highlighted(self):
        self.ticket_price.click_ticket_price_tab()
        self.assertTrue(self.ticket_price.is_active_tab_highlighted())
        
    # PRI - 005
    def test_PRI_005_check_price_from_timetable(self):
        # Mở trang Timetable
        self.driver.get("http://railwayb2.somee.com/Page/TrainTimeListPage.cshtml")

        # Đợi bảng load
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC

        WAIT = WebDriverWait(self.driver, 10)

        # Tìm tất cả link có chứa chữ 'price'
        buttons = WAIT.until(
            EC.presence_of_all_elements_located(
                (By.XPATH, "//a[contains(text(),'price')]")
            )
        )

        # Check có button hay không
        self.assertGreater(len(buttons), 0)

        # Click thử button đầu tiên
        buttons[0].click()

        # Kiểm tra đã chuyển trang chưa
        self.assertIn("TicketPrice", self.driver.current_url)
        
    def tearDown(self):
        self.driver.quit()
        
if __name__ == "__main__":
    unittest.main()