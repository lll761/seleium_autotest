import requests
class WebTest:
    def __init__(self,use_proxy=False):
        self.session = requests.Session()
        if use_proxy:
            self.session.proxies.update({
                "http": "http://127.0.0.1:8888",
                "https": "http://127.0.0.1:8888"
            })
    def login(self,username = "byhy",password = "sdfsdf"):
        response = self.session.post(
            'http://127.0.0.1:8234',
            json={
                "username": username,
                "password": password
            }
        )
        result = response.json()
        return result
    def select_devicemodel(self,pagesize = 10,pagenum = 1,keywords = None):
        response = self.session.get(
            'http://127.0.0.1:8234/api/operator/devicemodel/list',
            params={
                "pagesize": pagesize,
                "pagenum": pagenum,
                "keywords": keywords
            }
        )
        return response
    def add_devicemodel_test(self,name,dtypeid,desc):
        response = self.session.post(
            'http://127.0.0.1:8234/api/operator/devicemodel/add',
            json={
                "name": name,
                "dtypeid": dtypeid,
                "desc": desc
            }
        )
        result = response.json()
        return result
    def del_devicemodel_test(self,id):
        response = self.session.DELETE(
            'http://127.0.0.1:8234/api/operator/devicemodel/delete',
            json={
                "id": id
            }
        )
        result = response.json()
        return result
    def modify_devicemodel_test(self,desc,dtypeid,id,name):
        response = self.session.PUT(
            'http://127.0.0.1:8234/api/operator/devicemodel/modify',
            json={
                "desc": desc,
                "dtypeid": dtypeid,
                "id"   : id,
                "name" : name
            }
        )
        result = response.json()
        return result
    def add_store(self,charge_rule,desc,name,rule_type_id):
        response = self.session.POST(
            'http://127.0.0.1:8234/api/operator/svcrule/add',
            json={
                "charge_rule": charge_rule,
                "desc": desc,
                "name"   : name,
                "rule_type_id" : rule_type_id
            }
        )
        result = response.json()
        return result
    def add_device(self,sn,desc,svc_rule_id,device_model_id):
        response = self.session.POST(
            'http://127.0.0.1:8234/api/operator/device/add',
            json={
                "sn": sn,
                "desc": desc,
                "svc_rule_id"   : svc_rule_id,
                "device_model_id" : device_model_id
            }
        )
        result = response.json()
        return result
        