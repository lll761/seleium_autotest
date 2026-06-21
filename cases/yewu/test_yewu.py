from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
import time

class TestDeviceCom:
    """设备类型 —— 添加操作"""

    @classmethod
    def setup_class(cls):
        cls.wd.find_element(By.CSS_SELECTOR, 'input#username').send_keys('byhy')
        cls.wd.find_element(By.CSS_SELECTOR, 'input#password').send_keys('sdfsdf')
        cls.wd.find_element(By.CSS_SELECTOR, 'button#loginBtn').click()
        time.sleep(1)
        cls.sure = cls.wd.find_element(By.CSS_SELECTOR, 'div.add-one-area > span.btn')
        assert cls.sure.text == '添加', '登录成功、进入到管理页面内'
    
    def teardown_method(self):
        try:
            self.element = self.wd.find_element(By.CSS_SELECTOR, 'div.result-list-item-btn-bar span.btn-no-border')
            self.element.click()
            assert self.wd.switch_to.alert.text == "确定要删除本记录吗？"
            self.wd.switch_to.alert.accept()
            
        except Exception:
            pass
    
    def SMP_service_rule_001(self):
        self.list = ["全国-电瓶车充电费率1","1","10","10","千瓦时","1元","无"]
        self.element = self.wd.find_element(By.CSS_SELECTOR, 'span.btn')
        if self.element.text == '添加':
            self.element.click()
        time.sleep(1)
        self.element = self.wd.find_element(By.CSS_SELECTOR, 'div.field input')
        self.element.send_keys("全国-电瓶车充电费率1")
        time.sleep(1)
        self.element = Select(self.wd.find_element(By.CSS_SELECTOR, 'select.input-xl'))
        self.element.select_by_value("1")
        time.sleep(1)
        self.elements = self.wd.find_elements(By.CSS_SELECTOR, 'div.field input')
        self.element[1].send_keys('0.1')
        self.element[2].send_keys('2')
        time.sleep(1)
        self.elements = self.wd.find_elements(By.CSS_SELECTOR, 'div.fee-rate input')
        self.element[0].send_keys('千瓦时')
        self.element[1].send_keys('1元')
        time.sleep(1)
        self.elements = self.wd.find_elements(By.CSS_SELECTOR, 'div.field input')
        self.elements[3].send_keys("无")
        time.sleep(1)
        self.elements = self.wd.find_elements(By.CSS_SELECTOR, 'div.field span.field-value')
        assert self.elements[0] in self.list
        assert self.elements[1] in self.list
        assert self.elements[3] in self.list
        assert self.elements[4] in self.list
        assert self.elements[5] in self.list
        self.element = self.wd.find_element(By.CSS_SELECTOR, 'div.add-one-area span.btn')
        if self.element.text == '取消':
            self.element.click()

    def SMP_service_rule_001(self):
        self.list = ["全国-电瓶车充电费率1","1","10","10","千瓦时","1元","无"]
        self.element = self.wd.find_element(By.CSS_SELECTOR, 'span.btn')
        if self.element.text == '添加':
            self.element.click()
        time.sleep(1)
        self.element = self.wd.find_element(By.CSS_SELECTOR, 'div.field input')
        self.element.send_keys("全国-电瓶车充电费率1")
        time.sleep(1)
        self.element = Select(self.wd.find_element(By.CSS_SELECTOR, 'select.input-xl'))
        self.element.select_by_value("2")
        time.sleep(1)
        self.elements = self.wd.find_elements(By.CSS_SELECTOR, 'div.field input')
        self.element[1].send_keys('2')
        self.element[2].send_keys('10')
        time.sleep(1)

        self.elements = self.wd.find_elements(By.CSS_SELECTOR, 'div.field span.field-value')
        assert self.elements[0] in self.list
        assert self.elements[1] in self.list
        assert self.elements[3] in self.list
        assert self.elements[4] in self.list
        assert self.elements[5] in self.list
        self.element = self.wd.find_element(By.CSS_SELECTOR, 'div.add-one-area span.btn')
        if self.element.text == '取消':
            self.element.click()
    


        
        
        

        
        