from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select
import random
import time


class TestDeviceCom:
    """设备类型 —— 添加操作"""

    @classmethod
    def setup_class(cls):
        """登录系统"""
        wait = WebDriverWait(cls.wd, 10)

        cls.wd.find_element(By.CSS_SELECTOR, 'input#username').send_keys('byhy')
        cls.wd.find_element(By.CSS_SELECTOR, 'input#password').send_keys('sdfsdf')
        cls.wd.find_element(By.CSS_SELECTOR, 'button#loginBtn').click()

        wait.until(EC.url_changes('http://127.0.0.1:8234/login.html'))
        cls.wd.get('http://127.0.0.1:8234/index.html#/devicemodel')
        time.sleep(1)

        sure = wait.until(EC.visibility_of_element_located(
            (By.CSS_SELECTOR, 'div.add-one-area > span.btn')))
        assert sure.text == '添加', '登录成功、进入到管理页面内'

    def teardown_method(self):
        """每个测试后清理：删除刚添加的数据"""
        try:
            wait = WebDriverWait(self.wd, 5)
            btn = wait.until(EC.element_to_be_clickable(
                (By.CSS_SELECTOR,
                 'div.result-list-item-btn-bar span.btn-no-border')))
            btn.click()
            alert = wait.until(EC.alert_is_present())
            assert alert.text == "确定要删除本记录吗？"
            alert.accept()
            element = wait.until(EC.presence_of_element_located(
                (By.CSS_SELECTOR, 'div.result-list p')))
            assert element.text == "系统中还没有相应数据"
        except Exception:
            pass

    def _open_form(self):
        wait = WebDriverWait(self.wd, 10)
        btn = wait.until(EC.element_to_be_clickable(
            (By.CSS_SELECTOR, 'div.add-one-area > span.btn')))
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
        time.sleep(1)

    def _fill_field(self, selector, text):
        wait = WebDriverWait(self.wd, 10)
        el = wait.until(EC.visibility_of_element_located(
            (By.CSS_SELECTOR, selector)))
        el.clear()
        el.send_keys(text)

    def _submit(self):
        wait = WebDriverWait(self.wd, 10)
        wait.until(EC.element_to_be_clickable(
            (By.CSS_SELECTOR,
             'div.add-one-submit-btn-div span.btn'))).click()
        time.sleep(0.5)

    def _verify_added(self, decide_list):
        wait = WebDriverWait(self.wd, 10)
        wait.until(EC.presence_of_element_located(
            (By.CSS_SELECTOR,
             'div.result-list-item-info div span.field-value')))
        elements = self.wd.find_elements(
            By.CSS_SELECTOR,
            'div.result-list-item-info div span.field-value')
        found = [item.text for item in elements if item.text in decide_list]
        assert len(found) > 0, f"添加失败，期望 {decide_list}，实际 {found}"

    def _close_form(self):
        try:
            wait = WebDriverWait(self.wd, 3)
            btn = wait.until(EC.element_to_be_clickable(
                (By.CSS_SELECTOR, 'div.add-one-area span.btn')))
            if btn.text == "取消":
                btn.click()
        except Exception:
            pass

    def test_SMP_device_model_001(self):
        decide_list = []

        self._open_form()

        self._select_type("1")
        select = Select(self.wd.find_element(
            By.CSS_SELECTOR, 'select#device-type'))
        decide_list.append(select.first_selected_option.text)

        self._fill_field(
            'input#device-model.input-xl', "elife-canbinlocker-g22-10-20-40")
        decide_list.append("elife-canbinlocker-g22-10-20-40")

        self._fill_field(
            'input#device-model-desc.input-xl', "南京e生活存储柜-10大20中40小")
        decide_list.append("南京e生活存储柜-10大20中40小")

        self._submit()
        self._verify_added(decide_list)
        self._close_form()

    def test_SMP_device_model_002(self):
        """测试添加设备模型 with 随机中文字符"""
        decide_list = []

        self._open_form()

        self._select_type("1")
        select = Select(self.wd.find_element(
            By.CSS_SELECTOR, 'select#device-type'))
        decide_list.append(select.first_selected_option.text)

        s = "".join(chr(random.randint(0x4e00, 0x9fff)) for _ in range(100))
        self._fill_field('input#device-model', s)
        decide_list.append(s)

        self._fill_field(
            'input#device-model-desc', "南京e生活存储柜-10大20中40小")
        decide_list.append("南京e生活存储柜-10大20中40小")

        self._submit()
        self._verify_added(decide_list)
        self._close_form()

    def test_SMP_device_model_101(self):
        decide_list = []

        self._open_form()

        self._select_type("2")
        select = Select(self.wd.find_element(
            By.CSS_SELECTOR, 'select#device-type'))
        decide_list.append(select.first_selected_option.text)

        self._fill_field('input#device-model', "bokpower-charger-g22-220v450w")
        decide_list.append("bokpower-charger-g22-220v450w")

        self._fill_field(
            'input#device-model-desc', "杭州bok 2022款450瓦 电瓶车充电站")
        decide_list.append("杭州bok 2022款450瓦 电瓶车充电站")

        self._submit()
        self._verify_added(decide_list)
        self._close_form()

    def test_SMP_device_model_201(self):
        decide_list = []

        self._open_form()

        self._select_type("3")
        select = Select(self.wd.find_element(
            By.CSS_SELECTOR, 'select#device-type'))
        decide_list.append(select.first_selected_option.text)

        self._fill_field('input#device-model', "njcw-carwasher-g22-2s")
        decide_list.append("njcw-carwasher-g22-2s")

        self._fill_field(
            'input#device-model-desc', "南京e生活2022款洗车机 2个洗车位")
        decide_list.append("南京e生活2022款洗车机 2个洗车位")

        self._submit()
        self._verify_added(decide_list)
        self._close_form()

    def test_SMP_device_model_301(self):
        decide_list = []

        self._open_form()

        self._select_type("4")
        select = Select(self.wd.find_element(
            By.CSS_SELECTOR, 'select#device-type'))
        decide_list.append(select.first_selected_option.text)

        self._fill_field('input#device-model', "yixun-charger-g22-220v7kw")
        decide_list.append("yixun-charger-g22-220v7kw")

        self._fill_field(
            'input#device-model-desc', "南京易迅能源2022款7千瓦汽车充电站")
        decide_list.append("南京易迅能源2022款7千瓦汽车充电站")

        self._submit()
        self._verify_added(decide_list)
        self._close_form()


class TestDeviceModify:
    """设备类型 —— 修改操作"""

    @classmethod
    def setup_class(cls):
        """登录 + 添加一条数据用于修改"""
        wait = WebDriverWait(cls.wd, 10)

        cls.wd.find_element(By.CSS_SELECTOR, 'input#username').send_keys('byhy')
        cls.wd.find_element(By.CSS_SELECTOR, 'input#password').send_keys('sdfsdf')
        cls.wd.find_element(By.CSS_SELECTOR, 'button#loginBtn').click()

        wait.until(EC.url_changes('http://127.0.0.1:8234/login.html'))
        cls.wd.get('http://127.0.0.1:8234/index.html#/devicemodel')
        time.sleep(1)

        btn = wait.until(EC.element_to_be_clickable(
            (By.CSS_SELECTOR, 'div.add-one-area > span.btn')))
        btn.click()
        time.sleep(0.5)

        select_el = wait.until(EC.visibility_of_element_located(
            (By.CSS_SELECTOR, 'select#device-type')))
        option = select_el.find_element(
            By.CSS_SELECTOR, 'option[value="1"]')
        option.click()
        time.sleep(1)

        wait.until(EC.visibility_of_element_located(
            (By.CSS_SELECTOR, 'input#device-model')))
        cls.wd.find_element(
            By.CSS_SELECTOR, 'input#device-model').send_keys(
            "elife-canbinlocker-g22-10-20-40")
        cls.wd.find_element(
            By.CSS_SELECTOR, 'input#device-model-desc').send_keys(
            "南京e生活存储柜-10大20中40小")

        wait.until(EC.element_to_be_clickable(
            (By.CSS_SELECTOR,
             'div.add-one-submit-btn-div span.btn'))).click()
        time.sleep(1)

    @classmethod
    def teardown_class(cls):
        """类结束后清理数据"""
        try:
            wait = WebDriverWait(cls.wd, 5)
            btn = wait.until(EC.element_to_be_clickable(
                (By.CSS_SELECTOR,
                 'div.result-list-item-btn-bar span.btn-no-border')))
            btn.click()
            alert = wait.until(EC.alert_is_present())
            assert alert.text == "确定要删除本记录吗？"
            alert.accept()
            time.sleep(0.5)
        except Exception:
            pass

    def test_device_model_501(self):
        wait = WebDriverWait(self.wd, 10)
        decide_list = []

        wait.until(EC.presence_of_element_located(
            (By.CSS_SELECTOR,
             'div.result-list-item-info div span.field-value')))

        item = self.wd.find_element(By.CSS_SELECTOR,
                                    'div.result-list-item')
        modify_btns = item.find_elements(
            By.CSS_SELECTOR,
            '.result-list-item-btn-bar span.btn-no-border')
        modify_btns[1].click()
        time.sleep(1)

        edit_form = wait.until(EC.visibility_of_element_located(
            (By.CSS_SELECTOR, 'div.edit-one-form')))

        select_el = edit_form.find_element(
            By.CSS_SELECTOR, 'select#device-type')
        option = select_el.find_element(
            By.CSS_SELECTOR, 'option[value="3"]')
        option.click()
        time.sleep(1)

        select_text = Select(select_el).first_selected_option.text
        decide_list.append(select_text)

        inputs = edit_form.find_elements(
            By.CSS_SELECTOR, 'input.input-xl')
        inputs[0].clear()
        inputs[0].send_keys("njcw-carwasher-g22-2s")
        decide_list.append("njcw-carwasher-g22-2s")

        inputs[1].clear()
        inputs[1].send_keys("南京e生活2022款洗车机 2个洗车位")
        decide_list.append("南京e生活2022款洗车机 2个洗车位")

        result_item = self.wd.find_element(
            By.CSS_SELECTOR, 'div.result-list-item')
        confirm_btn = result_item.find_element(
            By.CSS_SELECTOR,
            '.result-list-item-btn-bar span.btn-no-border')
        confirm_btn.click()
        time.sleep(1)

        elements = self.wd.find_elements(
            By.CSS_SELECTOR,
            'div.result-list-item-info div span.field-value')
        found = [item.text for item in elements
                 if item.text in decide_list]
        assert len(found) > 0, \
            f"修改失败，期望 {decide_list}，实际 {found}"


class TestDeviceDel:
    """设备类型 —— 删除操作"""

    @classmethod
    def setup_class(cls):
        """登录 + 添加一条数据用于删除"""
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
            'http://127.0.0.1:8234/index.html#/devicemodel')
        time.sleep(1)

        btn = wait.until(EC.element_to_be_clickable(
            (By.CSS_SELECTOR,
             'div.add-one-area > span.btn')))
        btn.click()
        time.sleep(0.5)

        select_el = wait.until(EC.visibility_of_element_located(
            (By.CSS_SELECTOR, 'select#device-type')))
        option = select_el.find_element(
            By.CSS_SELECTOR, 'option[value="1"]')
        option.click()
        time.sleep(1)

        wait.until(EC.visibility_of_element_located(
            (By.CSS_SELECTOR, 'input#device-model')))
        cls.wd.find_element(
            By.CSS_SELECTOR, 'input#device-model').send_keys(
            "elife-canbinlocker-g22-10-20-40")
        cls.wd.find_element(
            By.CSS_SELECTOR,
            'input#device-model-desc').send_keys(
            "南京e生活存储柜-10大20中40小")

        wait.until(EC.element_to_be_clickable(
            (By.CSS_SELECTOR,
             'div.add-one-submit-btn-div span.btn'))).click()
        time.sleep(1)

        wait.until(EC.presence_of_element_located(
            (By.CSS_SELECTOR,
             'div.result-list-item-info div span.field-value')))

    def test_device_model_601(self):
        wait = WebDriverWait(self.wd, 10)

        wait.until(EC.presence_of_element_located(
            (By.CSS_SELECTOR,
             'div.result-list-item-info div span.field-value')))

        item = self.wd.find_element(
            By.CSS_SELECTOR, 'div.result-list-item')
        btn = item.find_element(
            By.CSS_SELECTOR,
            '.result-list-item-btn-bar span.btn-no-border')
        btn.click()

        alert = wait.until(EC.alert_is_present())
        assert alert.text == "确定要删除本记录吗？"
        alert.accept()
        time.sleep(2)

        elements = self.wd.find_elements(
            By.CSS_SELECTOR,
            'div.result-list-item-info div span.field-value')
        found = [e.text for e in elements
                 if "elife-canbinlocker-g22-10-20-40" in e.text]
        assert len(found) == 0, \
            f"删除失败，仍找到: {found}"


class TestServiceRuleAdd:
    """业务规则 —— 添加操作"""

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
            'http://127.0.0.1:8234/index.html#/svcrule')
        time.sleep(1)

        sure = wait.until(EC.visibility_of_element_located(
            (By.CSS_SELECTOR,
             'div.add-one-area > span.btn')))
        assert sure.text == '添加', \
            '登录成功、进入到业务规则管理页面内'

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
                (By.CSS_SELECTOR, 'select#rule_type_id')))

    def _select_rule_type(self, type_text):
        wait = WebDriverWait(self.wd, 10)
        select_el = wait.until(EC.visibility_of_element_located(
            (By.CSS_SELECTOR, 'select#rule_type_id')))
        options = select_el.find_elements(
            By.CSS_SELECTOR, 'option')
        for opt in options:
            if type_text in opt.text:
                opt.click()
                break
        time.sleep(1)

    def _fill_name(self, name):
        wait = WebDriverWait(self.wd, 10)
        name_input = wait.until(EC.visibility_of_element_located(
            (By.CSS_SELECTOR,
             'div.add-one-form .field input')))
        name_input.clear()
        name_input.send_keys(name)

    def _fill_min_est_fee(self, min_fee, est_fee):
        wait = WebDriverWait(self.wd, 10)
        number_inputs = wait.until(
            EC.presence_of_all_elements_located(
                (By.CSS_SELECTOR,
                 'div.add-one-form'
                 ' .field input[type="number"]')))
        number_inputs[0].clear()
        number_inputs[0].send_keys(str(min_fee))
        number_inputs[1].clear()
        number_inputs[1].send_keys(str(est_fee))

    def _fill_fee_rates(self, rates):
        wait = WebDriverWait(self.wd, 10)
        for i, rate in enumerate(rates):
            if i > 0:
                add_btn = wait.until(
                    EC.element_to_be_clickable(
                        (By.XPATH,
                         '//div[contains(@class,"add-one-form")]'
                         '//div[contains(@class,"fee-rate-list")]'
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
                inputs[0].clear()
                inputs[0].send_keys(rate['svc_code'])
                inputs[1].clear()
                inputs[1].send_keys(rate['unit'])
                inputs[2].clear()
                inputs[2].send_keys(str(rate['price']))
            else:
                inputs[0].clear()
                inputs[0].send_keys(rate['unit'])
                inputs[1].clear()
                inputs[1].send_keys(str(rate['price']))

    def _submit(self):
        wait = WebDriverWait(self.wd, 10)
        wait.until(EC.element_to_be_clickable(
            (By.CSS_SELECTOR,
             'div.add-one-submit-btn-div span.btn'
             ))).click()
        time.sleep(0.5)

    def _verify_added(self, name):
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
                 if name in item.text]
        assert len(found) > 0, \
            f"添加失败，期望含 {name}"

    def test_service_rule_001(self):
        """SMP-service-rule-001: 添加 预付费-下发业务量"""
        self._open_form()
        self._select_rule_type("预付费-下发业务量")
        self._fill_name("全国-电瓶车充电费率1")
        self._fill_min_est_fee(0.1, 2)
        self._fill_fee_rates([{'unit': '千瓦时', 'price': 1}])
        self._submit()
        self._verify_added("全国-电瓶车充电费率1")

    def test_service_rule_101(self):
        """SMP-service-rule-101: 添加 预付费-下发费用"""
        self._open_form()
        self._select_rule_type("预付费-下发费用")
        self._fill_name("南京-洗车机费率1")
        self._fill_min_est_fee(2, 10)
        self._submit()
        self._verify_added("南京-洗车机费率1")

    def test_service_rule_201(self):
        """SMP-service-rule-201: 添加 后付费-上报业务量"""
        self._open_form()
        self._select_rule_type("后付费-上报业务量")
        self._fill_name("南京-存储柜费率1")
        self._fill_fee_rates([
            {'svc_code': '100L', 'unit': '小时', 'price': 2},
            {'svc_code': '50L', 'unit': '小时', 'price': 1},
            {'svc_code': '10L', 'unit': '小时', 'price': 0.5},
        ])
        self._submit()
        self._verify_added("南京-存储柜费率1")


class TestServiceRuleDel:
    """业务规则 —— 清理"""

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
            'http://127.0.0.1:8234/index.html#/svcrule')
        time.sleep(1)

    def test_service_rule_delete_all(self):
        """删除所有业务规则"""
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
