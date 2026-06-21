from selenium.webdriver.common.by import By
import time


class TestRight:
    """正常登录流程测试"""

    def test_SMP_login_001(self):
        """正确用户名+正确密码 → 登录成功"""
        self.wd.find_element(By.CSS_SELECTOR, 'input#username').send_keys('byhy')
        self.wd.find_element(By.CSS_SELECTOR, 'input#password').send_keys('sdfsdf')
        self.wd.find_element(By.CSS_SELECTOR, 'button#loginBtn').click()
        sure = self.wd.find_element(By.CSS_SELECTOR, 'div span.btn')
        assert sure.text == '添加', '登录成功、进入到管理页面内'


class Test_notright:
    """异常登录流程测试"""

    @classmethod
    def setup_class(cls):
        cls.element = None
        cls.element1 = None
        cls.element2 = None

    def teardown_method(self):
        """关闭弹窗 + 清理输入框"""
        try:
            self.wd.switch_to.alert.accept()
        except Exception:
            pass
        if self.element:
            try:
                self.element.clear()
            except Exception:
                pass
        if self.element1:
            try:
                self.element1.clear()
            except Exception:
                pass

    def test_SMP_login_002(self):
        """不输入用户名，只输入密码 → 提示'请输入用户名'"""
        self.element = self.wd.find_element(By.CSS_SELECTOR, 'input#password')
        self.element.send_keys('sdfsdf')
        self.element2 = self.wd.find_element(By.CSS_SELECTOR, 'button#loginBtn')
        self.element2.click()
        time.sleep(0.5)
        result = self.wd.switch_to.alert.text
        assert result == '请输入用户名', '请输入用户名,登录失败'

    def test_SMP_login_003(self):
        """输入用户名，不输入密码 → 提示'请输入密码'"""
        self.element = self.wd.find_element(By.CSS_SELECTOR, 'input#username')
        self.element.send_keys('byhy')
        self.element2 = self.wd.find_element(By.CSS_SELECTOR, 'button#loginBtn')
        self.element2.click()
        time.sleep(0.5)
        result = self.wd.switch_to.alert.text
        assert result == '请输入密码', '请输入密码,登录失败'

    def test_SMP_login_004(self):
        """正确用户名+错误密码 → 提示'用户名或者密码错误'"""
        self.element = self.wd.find_element(By.CSS_SELECTOR, 'input#username')
        self.element.send_keys('byhy')
        self.element1 = self.wd.find_element(By.CSS_SELECTOR, 'input#password')
        self.element1.send_keys('sdfsdfg')
        self.element2 = self.wd.find_element(By.CSS_SELECTOR, 'button#loginBtn')
        self.element2.click()
        time.sleep(0.5)
        result = self.wd.switch_to.alert.text
        assert result == '登录失败： 用户名或者密码错误', '登录失败!'
    
    def test_SMP_login_005(self):
        """对名，错密'"""
        self.element = self.wd.find_element(By.CSS_SELECTOR, 'input#username')
        self.element.send_keys('byhy')
        self.element1 = self.wd.find_element(By.CSS_SELECTOR, 'input#password')
        self.element1.send_keys('sdfsd')
        self.element2 = self.wd.find_element(By.CSS_SELECTOR, 'button#loginBtn')
        self.element2.click()
        time.sleep(0.5)
        result = self.wd.switch_to.alert.text
        assert result == '登录失败： 用户名或者密码错误', '登录失败!'

    def test_SMP_login_006(self):
        """不存在的用户名 → 提示'用户名不存在'"""
        self.element = self.wd.find_element(By.CSS_SELECTOR, 'input#username')
        self.element.send_keys('byhyu')
        self.element1 = self.wd.find_element(By.CSS_SELECTOR, 'input#password')
        self.element1.send_keys('sdfsdf')
        self.element2 = self.wd.find_element(By.CSS_SELECTOR, 'button#loginBtn')
        self.element2.click()
        time.sleep(0.5)
        result = self.wd.switch_to.alert.text
        assert result == '登录失败： 用户名不存在', '登录失败!'
    
    def test_SMP_login_007(self):
        """不存在的用户名 → 提示'用户名不存在'"""
        self.element = self.wd.find_element(By.CSS_SELECTOR, 'input#username')
        self.element.send_keys('byh')
        self.element1 = self.wd.find_element(By.CSS_SELECTOR, 'input#password')
        self.element1.send_keys('sdfsdf')
        self.element2 = self.wd.find_element(By.CSS_SELECTOR, 'button#loginBtn')
        self.element2.click()
        time.sleep(0.5)
        result = self.wd.switch_to.alert.text
        assert result == '登录失败： 用户名不存在', '登录失败!'
    
    def test_SMP_login_008(self):
        """不存在的用户名 → 提示'用户名不存在'"""
        self.element = self.wd.find_element(By.CSS_SELECTOR, 'input#username')
        self.element.send_keys('byhyu')
        self.element1 = self.wd.find_element(By.CSS_SELECTOR, 'input#password')
        self.element1.send_keys('sdfsd')
        self.element2 = self.wd.find_element(By.CSS_SELECTOR, 'button#loginBtn')
        self.element2.click()
        time.sleep(0.5)
        result = self.wd.switch_to.alert.text
        assert result == '登录失败： 用户名不存在', '登录失败!'
    
    
    
