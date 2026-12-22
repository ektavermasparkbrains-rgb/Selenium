import pytest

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
