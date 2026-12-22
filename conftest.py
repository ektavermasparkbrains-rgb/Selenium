import datetime
from pathlib import Path
import re

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.fixture(scope="class", autouse=True)
def browser_setup(request):
    chrome_options = Options()
    # Selenium Manager (built into Selenium 4.6+) downloads the matching chromedriver automatically
    driver = webdriver.Chrome(options=chrome_options)
    driver.implicitly_wait(10)
    if request.cls is not None:
        request.cls.driver = driver
    yield driver
    driver.quit()

@pytest.hookimpl(tryfirst=True)
def pytest_configure(config):
    today = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    report_dir = Path("hrmreports", today)
    report_dir.mkdir(parents=True, exist_ok=True)
    config.option.htmlpath = str(report_dir / f"report_{today}.html")
    config.option.self_contained_html = True


def pytest_html_report_title(report):
    report.title = "HRM Test Report"


