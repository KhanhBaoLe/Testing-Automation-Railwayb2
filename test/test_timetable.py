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
from pages.timetable_page import TimetablePage

class TestTimetable(unittest.TestCase):
    
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.implicitly_wait(5)
        self.driver.get("http://railwayb2.somee.com")
        self.home = HomePage(self.driver)
        self.timetable = TimetablePage(self.driver)
        
    # TIM-001 - Verify UI
    def test_TIM_001_verify_ui(self):
        self.home.go_to_timetable_page()
        
        self.assertTrue(self.timetable.is_header_displayed())
        self.assertTrue(self.timetable.is_navbar_displayed())
        self.assertTrue(self.timetable.is_footer_displayed())
        
    # TIM-002 - Verity trip detail view
    def test_TIM_002_view_trip_details(self):
        self.home.go_to_timetable_page()
        buttons = self.timetable.get_check_price_buttons()
        self.assertGreater(len(buttons), 0)
                
    # TIM-003 - Verify check ticket price
    def test_TIM_003_check_ticket_price(self):
        self.home.go_to_timetable_page()
        self.timetable.click_first_check_price()
        page_source = self.driver.page_source.lower()

        self.assertTrue(
            "price" in page_source or
            "ticket" in page_source or
            "$" in page_source
        )
                
    # TIM-004 - Verify timetable tab highlighted
    def test_TIM_004_tab_highlighted(self):
        self.home.go_to_timetable_page()
        active = self.timetable.get_active_tab_text()
        self.assertIn("Timetable", active)
        
    # TIM-005 - Verify Book Ticket navigation
    def test_TIM_005_book_ticket(self):
        self.home.go_to_timetable_page()
        self.timetable.click_first_book_ticket()
        self.assertTrue(
            "Login" in self.driver.current_url or
            "BookTicket" in self.driver.current_url
        )        
    def tearDown(self):
        self.driver.quit()
        
if __name__ == "__main__":
    unittest.main()