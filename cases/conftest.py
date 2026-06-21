import pytest
from selenium import webdriver

@pytest.fixture(scope='class', autouse=True)
def driver_setup(request):
    options = webdriver.EdgeOptions()
    options.add_experimental_option('excludeSwitches', ['enable-logging'])
    wd = webdriver.Edge(options=options)
    wd.get('http://127.0.0.1:8234/login.html')
    wd.implicitly_wait(10)

    request.cls.wd = wd

    yield

    wd.quit()
