import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from hrmpages.LoginPage import LoginPage
from hrmhelper.config import BaseUrl, Username, Password


@pytest.mark.usefixtures("browser_setup")
class Test_Login:

    def setup_method(self):
        self.driver.get(BaseUrl)
        self.driver.maximize_window()
        self.login_page = LoginPage(self.driver)

    def test_valid_login(self):
        self.login_page.login(Username, Password)
        WebDriverWait(self.driver, 10).until(EC.url_contains("dashboard"))
        assert "dashboard" in self.driver.current_url
