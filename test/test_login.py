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

from pages.login_page import LoginPage
from pages.home_page import HomePage


class TestCase01(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.implicitly_wait(5)

        self.login_page = LoginPage(self.driver)
        self.home_page = HomePage(self.driver)

        self.driver.get('http://railwayb2.somee.com/')

    # LOG-002	Verify that user can login successfully with a valid account.
    def test_login(self):
        self.home_page.go_to_login_page()

        self.login_page.login('cijnuj@ramcloud.us', '123456789')

        self.assertEqual(self.home_page.get_welcome_msg(), 'Welcome cijnuj@ramcloud.us')
        
    # LOG-003	Verify that password is masked.
    def test_login_password_masked(self):
        self.home_page.go_to_login_page()
        password_field = self.driver.find_element(*self.login_page.PASSWORD_TXT_LOCATOR)
        field_type = password_field.get_attribute("type")
        self.assertEqual(
            field_type, "password",
            f"Expected password field to be masked (type = password), but got (field_type)"
        )
    
    # LOG-004	Verify that an error message displays when user tries to login with non-existing email.
    def test_login_non_existing_email(self):
        self.home_page.go_to_login_page()
        fake_email = "nonexisting123@gmail.com"
        fake_password = "123456"
        self.login_page.login(fake_email, fake_password)
        self.assertIn("Invalid username or password", self.login_page.get_error_message())
        
    # LOG-005	Verify that error messages are displayed when users login with invalid email format.
    def test_login_invalid_email(self):
        self.home_page.go_to_login_page()
        self.login_page.enter_email("abc123")
        self.login_page.enter_password("123456")
        self.login_page.click_login_btn()
        self.assertIn("Invalid username", self.login_page.get_error_message())

    # LOG-006	Verify that an error message displays when user tries to login with leaving email blank.
    def test_login_blank_email(self):
        self.home_page.go_to_login_page()
        self.login_page.enter_email("")
        self.login_page.enter_password("123456")
        self.login_page.click_login_btn()
        self.assertIn("There was a problem with your login", self.login_page.get_error_message())
        
    # LOG-007   Login button clickable
    def test_login_button_clickable(self):
        self.home_page.go_to_login_page()
        btn = self.driver.find_element(*self.login_page.LOGIN_BTN_LOCATOR)
        self.assertTrue(btn.is_enabled())
        
    # LOG-008	Verify that error messages are displayed when users login with invalid password.
    def test_invalid_password(self):
        self.home_page.go_to_login_page()
        valid_email ="Anyemail123@gmail.com"
        invalid_password = "wrongpassword123"
        self.login_page.login(valid_email, invalid_password)
        self.login_page.click_login_btn()
        self.assertIn("There was a problem with your login", self.login_page.get_error_message())
        
    # LOG-009	Verify that an error message displays when user tries to login with leaving password blank.
    def test_login_blank_password(self):
        self.home_page.go_to_login_page()
        self.login_page.enter_email("abc@gmail.com")
        self.login_page.enter_password("")
        self.login_page.click_login_btn()
        self.assertIn("There was a problem with your login", self.login_page.get_error_message())
        
    # LOG-011	Verify that login is locked if user tries to Login incorrectly 5 times.
    def test_login_incorrectly_5_times(self):
        driver = self.driver
        wait = WebDriverWait(driver, 10)

        for _ in range(5):
            driver.get("http://railwayb2.somee.com/Account/Login.cshtml")

            email_input = wait.until(
                EC.presence_of_element_located((By.ID, "username"))
            )
            password_input = driver.find_element(By.ID, "password")

            login_btn = driver.find_element(By.CSS_SELECTOR, "input[value='Login']")

            email_input.clear()
            password_input.clear()

            email_input.send_keys("test@gmail.com")
            password_input.send_keys("wrongpass")
            login_btn.click()
            time.sleep(1)

        msg = wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "p.message.error.LoginForm"))
        )

        self.assertIn("invalid username or password", msg.text.lower())


    # LOG-011	Verify that user can navigate to the corresponding pages when clicking on the link.

    # LOG-011	Verify that user can navigate to all tabs when not logged in
    def test_when_not_log_in(self):
        # Danh sách tên tab (tìm gần đúng)
        tabs = [
            "Home",
            "FAQ",
            "Contact",
            "Timetable",
            "Ticket"
        ]

        for tab in tabs:
            try:
                self.driver.find_element(By.PARTIAL_LINK_TEXT, tab).click()
                time.sleep(1)

                # Khi chưa login thì không được vào trang tài khoản
                self.assertNotIn("/Account", self.driver.current_url)

            except NoSuchElementException:
                print(f"⚠️ Tab '{tab}' không tồn tại – bỏ qua")

        # Các tab không được xuất hiện khi chưa login
        restricted = ["My ticket", "Change password", "Logout"]
        page_source = self.driver.page_source

        for item in restricted:
            self.assertNotIn(item, page_source)

            
    def tearDown(self):
        self.driver.quit()
    
if __name__ == '__main__':
    unittest.main()