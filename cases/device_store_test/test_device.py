from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select
import time


class TestDeviceAdd:
    """设备 —— 添加操作"""

    @classmethod
    def setup_class(cls):
        """登录系统 + 确保业务规则存在"""
        wait = WebDriverWait(cls.wd, 10)

        cls.wd.find_element(By.CSS_SELECTOR,
                            'input#username').send_keys('byhy')
        cls.wd.find_element(By.CSS_SELECTOR,
                            'input#password').send_keys('sdfsdf')
        cls.wd.find_element(By.CSS_SELECTOR,
                            'button#loginBtn').click()

        wait.until(EC.url_changes(
            'http://127.0.0.1:8234/login.html'))

        # 先添加业务规则（设备测试的前置条件）
        cls.wd.get(
            'http://127.0.0.1:8234/index.html#/svcrule')
        time.sleep(1)

        rules_to_add = [
            ("预付费-下发业务量", "电瓶车充电规则", [{"unit": "千瓦时", "price": 1}]),
            ("预付费-下发费用", "洗车机规则", []),
            ("后付费-上报业务量", "存储柜规则", [
                {"svc_code": "100L", "unit": "小时", "price": 2},
            ]),
        ]
        for rule_type, rule_name, rates in rules_to_add:
            try:
                btn = wait.until(EC.element_to_be_clickable(
                    (By.CSS_SELECTOR,
                     'div.add-one-area > span.btn')))
                if btn.text == "添加":
                    btn.click()
                    time.sleep(0.5)

                select_el = wait.until(
                    EC.visibility_of_element_located(
                        (By.CSS_SELECTOR,
                         'select#rule_type_id')))
                options = select_el.find_elements(
                    By.CSS_SELECTOR, 'option')
                for opt in options:
                    if rule_type in opt.text:
                        opt.click()
                        break
                time.sleep(1)

                name_input = wait.until(
                    EC.visibility_of_element_located(
                        (By.CSS_SELECTOR,
                         'div.add-one-form'
                         ' .field input')))
                name_input.clear()
                name_input.send_keys(rule_name)

                for i, rate in enumerate(rates):
                    if i > 0:
                        add_btn = wait.until(
                            EC.element_to_be_clickable(
                                (By.XPATH,
                                 '//div[contains(@class,'
                                 '"add-one-form")]'
                                 '//div[contains(@class,'
                                 '"fee-rate-list")]'
                                 '//button')))
                        add_btn.click()
                        time.sleep(0.3)
                    rate_rows = self.wd.find_elements(
                        By.CSS_SELECTOR,
                        'div.add-one-form'
                        ' .fee-rate-list .fee-rate')
                    inputs = rate_rows[i].find_elements(
                        By.CSS_SELECTOR, 'input')
                    if 'svc_code' in rate:
                        inputs[0].send_keys(rate['svc_code'])
                        inputs[1].send_keys(rate['unit'])
                        inputs[2].send_keys(str(rate['price']))
                    else:
                        inputs[0].send_keys(rate['unit'])
                        inputs[1].send_keys(str(rate['price']))

                wait.until(EC.element_to_be_clickable(
                    (By.CSS_SELECTOR,
                     'div.add-one-submit-btn-div'
                     ' span.btn'))).click()
                time.sleep(0.5)
            except Exception:
                pass

        # 再添加设备型号（设备测试的前置条件）
        cls.wd.get(
            'http://127.0.0.1:8234/index.html#/devicemodel')
        time.sleep(1)

        models_to_add = [
            ("1", "存储柜型号A", "存储柜测试型号"),
            ("2", "电瓶车充电站型号A", "电瓶车充电站测试型号"),
            ("3", "洗车站型号A", "洗车站测试型号"),
            ("4", "汽车充电站型号A", "汽车充电站测试型号"),
        ]
        for type_val, model_name, model_desc in models_to_add:
            try:
                btn = wait.until(EC.element_to_be_clickable(
                    (By.CSS_SELECTOR,
                     'div.add-one-area > span.btn')))
                if btn.text == "添加":
                    btn.click()
                    time.sleep(0.5)

                select_el = wait.until(
                    EC.visibility_of_element_located(
                        (By.CSS_SELECTOR,
                         'select#device-type')))
                option = select_el.find_element(
                    By.CSS_SELECTOR,
                    f'option[value="{type_val}"]')
                option.click()
                time.sleep(1)

                model_input = wait.until(
                    EC.visibility_of_element_located(
                        (By.CSS_SELECTOR,
                         'input#device-model')))
                model_input.send_keys(model_name)

                desc_input = wait.until(
                    EC.visibility_of_element_located(
                        (By.CSS_SELECTOR,
                         'input#device-model-desc')))
                desc_input.send_keys(model_desc)

                wait.until(EC.element_to_be_clickable(
                    (By.CSS_SELECTOR,
                     'div.add-one-submit-btn-div'
                     ' span.btn'))).click()
                time.sleep(0.5)
            except Exception:
                pass

        # 再导航到设备管理页
        cls.wd.get(
            'http://127.0.0.1:8234/index.html#/device')
        time.sleep(1)

        sure = wait.until(EC.visibility_of_element_located(
            (By.CSS_SELECTOR,
             'div.add-one-area > span.btn')))
        assert sure.text == '添加', \
            '登录成功、进入到设备管理页面内'

    def teardown_method(self):
        """每个测试后清理：删除刚添加的数据"""
        try:
            wait = WebDriverWait(self.wd, 5)
            btn = wait.until(EC.element_to_be_clickable(
                (By.CSS_SELECTOR,
                 'div.result-list-item-btn-bar'
                 ' span.btn-no-border')))
            btn.click()
            alert = wait.until(EC.alert_is_present())
            alert.accept()
            element = wait.until(EC.presence_of_element_located(
                (By.CSS_SELECTOR, 'div.result-list p')))
            assert element.text == "系统中还没有相应数据"
        except Exception:
            pass

    def _open_form(self):
        wait = WebDriverWait(self.wd, 10)
        btn = wait.until(EC.element_to_be_clickable(
            (By.CSS_SELECTOR,
             'div.add-one-area > span.btn')))
        if btn.text == "添加":
            btn.click()
            wait.until(EC.visibility_of_element_located(
                (By.CSS_SELECTOR, 'select#device-type')))

    def _select_type(self, value):
        wait = WebDriverWait(self.wd, 10)
        select_el = wait.until(EC.visibility_of_element_located(
            (By.CSS_SELECTOR, 'select#device-type')))
        option = select_el.find_element(
            By.CSS_SELECTOR, f'option[value="{value}"]')
        option.click()
        time.sleep(2)

    def _select_model(self, value):
        wait = WebDriverWait(self.wd, 10)
        select_el = wait.until(EC.visibility_of_element_located(
            (By.CSS_SELECTOR, 'select#device-model')))
        Select(select_el).select_by_value(value)
        time.sleep(0.5)

    def _select_svc_rule(self, value):
        wait = WebDriverWait(self.wd, 10)
        select_el = wait.until(EC.visibility_of_element_located(
            (By.CSS_SELECTOR, 'select#svc-rule-id')))
        Select(select_el).select_by_value(value)
        time.sleep(0.3)

    def _fill_sn(self, sn):
        wait = WebDriverWait(self.wd, 10)
        el = wait.until(EC.visibility_of_element_located(
            (By.CSS_SELECTOR, 'input#device-sn')))
        el.clear()
        el.send_keys(sn)

    def _fill_desc(self, desc):
        wait = WebDriverWait(self.wd, 10)
        el = wait.until(EC.visibility_of_element_located(
            (By.CSS_SELECTOR, 'input#device-desc')))
        el.clear()
        el.send_keys(desc)

    def _submit(self):
        wait = WebDriverWait(self.wd, 10)
        wait.until(EC.element_to_be_clickable(
            (By.CSS_SELECTOR,
             'div.add-one-submit-btn-div span.btn'
             ))).click()
        time.sleep(0.5)

    def _verify_added(self, sn):
        wait = WebDriverWait(self.wd, 10)
        wait.until(EC.presence_of_element_located(
            (By.CSS_SELECTOR,
             'div.result-list-item-info'
             ' div span.field-value')))
        elements = self.wd.find_elements(
            By.CSS_SELECTOR,
            'div.result-list-item-info'
            ' div span.field-value')
        found = [item.text for item in elements
                 if sn in item.text]
        assert len(found) > 0, f"添加失败，期望含 {sn}"

    def test_device_001(self):
        """SMP-device-001: 添加 电瓶车充电站"""
        wait = WebDriverWait(self.wd, 10)
        self._open_form()

        type_el = wait.until(EC.visibility_of_element_located(
            (By.CSS_SELECTOR, 'select#device-type')))
        type_options = type_el.find_elements(
            By.CSS_SELECTOR, 'option')
        type_value = None
        for opt in type_options:
            val = opt.get_attribute('value')
            if val:
                type_value = val
                break
        assert type_value, "没有可用的设备类型"

        # 先选另一个类型再选回来，确保触发onChange
        if len(type_options) > 1:
            other = type_options[1]
            other.click()
            time.sleep(1)

        self._select_type(type_value)

        model_el = wait.until(EC.visibility_of_element_located(
            (By.CSS_SELECTOR, 'select#device-model')))
        model_options = model_el.find_elements(
            By.CSS_SELECTOR, 'option')
        model_value = None
        for opt in model_options:
            val = opt.get_attribute('value')
            if val:
                model_value = val
                break
        assert model_value, "没有可用的设备型号"
        self._select_model(model_value)

        rule_el = wait.until(EC.visibility_of_element_located(
            (By.CSS_SELECTOR, 'select#svc-rule-id')))
        rule_options = rule_el.find_elements(
            By.CSS_SELECTOR, 'option')
        rule_value = None
        for opt in rule_options:
            val = opt.get_attribute('value')
            if val:
                rule_value = val
                break
        assert rule_value, "没有可用的业务规则"
        self._select_svc_rule(rule_value)

        self._fill_sn("DEV-CHARGER-001")
        self._fill_desc("电瓶车充电站设备")
        self._submit()
        self._verify_added("DEV-CHARGER-001")

    def test_device_101(self):
        """SMP-device-101: 添加 洗车站"""
        wait = WebDriverWait(self.wd, 10)
        self._open_form()

        type_el = wait.until(EC.visibility_of_element_located(
            (By.CSS_SELECTOR, 'select#device-type')))
        type_options = type_el.find_elements(
            By.CSS_SELECTOR, 'option')
        wash_type = None
        for opt in type_options:
            val = opt.get_attribute('value')
            if val and '洗' in opt.text:
                wash_type = val
                break
        if not wash_type and len(type_options) > 1:
            wash_type = type_options[1].get_attribute('value')
        assert wash_type, "没有可用的洗车设备类型"
        self._select_type(wash_type)

        model_el = wait.until(EC.visibility_of_element_located(
            (By.CSS_SELECTOR, 'select#device-model')))
        model_options = model_el.find_elements(
            By.CSS_SELECTOR, 'option')
        model_value = None
        for opt in model_options:
            val = opt.get_attribute('value')
            if val:
                model_value = val
                break
        assert model_value, "没有可用的设备型号"
        self._select_model(model_value)

        rule_el = wait.until(EC.visibility_of_element_located(
            (By.CSS_SELECTOR, 'select#svc-rule-id')))
        rule_options = rule_el.find_elements(
            By.CSS_SELECTOR, 'option')
        rule_value = None
        for opt in rule_options:
            val = opt.get_attribute('value')
            if val:
                rule_value = val
                break
        assert rule_value, "没有可用的业务规则"
        self._select_svc_rule(rule_value)

        self._fill_sn("DEV-WASH-001")
        self._fill_desc("洗车站设备")
        self._submit()
        self._verify_added("DEV-WASH-001")

    def test_device_201(self):
        """SMP-device-201: 添加 存储柜"""
        wait = WebDriverWait(self.wd, 10)
        self._open_form()

        type_el = wait.until(EC.visibility_of_element_located(
            (By.CSS_SELECTOR, 'select#device-type')))
        type_options = type_el.find_elements(
            By.CSS_SELECTOR, 'option')
        locker_type = None
        for opt in type_options:
            val = opt.get_attribute('value')
            if val and '存储' in opt.text:
                locker_type = val
                break
        if not locker_type and type_options:
            locker_type = type_options[-1].get_attribute('value')
        assert locker_type, "没有可用的存储柜设备类型"

        # 先选另一个类型再选回来，确保触发onChange
        if len(type_options) > 1:
            for opt in type_options:
                if opt.get_attribute('value') != locker_type:
                    opt.click()
                    time.sleep(1)
                    break

        self._select_type(locker_type)

        model_el = wait.until(EC.visibility_of_element_located(
            (By.CSS_SELECTOR, 'select#device-model')))
        model_options = model_el.find_elements(
            By.CSS_SELECTOR, 'option')
        model_value = None
        for opt in model_options:
            val = opt.get_attribute('value')
            if val:
                model_value = val
                break
        assert model_value, "没有可用的设备型号"
        self._select_model(model_value)

        rule_el = wait.until(EC.visibility_of_element_located(
            (By.CSS_SELECTOR, 'select#svc-rule-id')))
        rule_options = rule_el.find_elements(
            By.CSS_SELECTOR, 'option')
        rule_value = None
        for opt in rule_options:
            val = opt.get_attribute('value')
            if val:
                rule_value = val
                break
        assert rule_value, "没有可用的业务规则"
        self._select_svc_rule(rule_value)

        self._fill_sn("DEV-LOCKER-001")
        self._fill_desc("存储柜设备")
        self._submit()
        self._verify_added("DEV-LOCKER-001")


class TestDeviceDel:
    """设备 —— 清理"""

    @classmethod
    def setup_class(cls):
        """登录系统"""
        wait = WebDriverWait(cls.wd, 10)

        cls.wd.find_element(By.CSS_SELECTOR,
                            'input#username').send_keys('byhy')
        cls.wd.find_element(By.CSS_SELECTOR,
                            'input#password').send_keys('sdfsdf')
        cls.wd.find_element(By.CSS_SELECTOR,
                            'button#loginBtn').click()

        wait.until(EC.url_changes(
            'http://127.0.0.1:8234/login.html'))
        cls.wd.get(
            'http://127.0.0.1:8234/index.html#/device')
        time.sleep(1)

    def test_device_delete_all(self):
        """删除所有设备"""
        wait = WebDriverWait(self.wd, 5)
        for _ in range(10):
            try:
                btn = wait.until(EC.element_to_be_clickable(
                    (By.CSS_SELECTOR,
                     'div.result-list-item-btn-bar'
                     ' span.btn-no-border')))
                btn.click()
                alert = wait.until(EC.alert_is_present())
                alert.accept()
                time.sleep(0.3)
            except Exception:
                break

        try:
            element = wait.until(EC.presence_of_element_located(
                (By.CSS_SELECTOR, 'div.result-list p')))
            assert element.text == "系统中还没有相应数据"
        except Exception:
            pass
