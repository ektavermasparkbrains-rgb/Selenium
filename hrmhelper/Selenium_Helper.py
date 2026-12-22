
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC



class Selenium_Helper:
    def __init__(self, driver):
        self.driver = driver

    def open_url(self, url):
        self.driver.get(url)

    def maximize_window(self):
        self.driver.maximize_window()

    def weblement_enter(self, locator, text):
        WebDriverWait(self.driver, 10).until(EC.presence_of_element_located(locator))
        self.driver.find_element(*locator).send_keys(text)

    def web_element_click(self, locator):
        WebDriverWait(self.driver, 10).until(EC.presence_of_element_located(locator))
        self.driver.find_element(*locator).click()

    def close_browser(self):
        self.driver.quit()