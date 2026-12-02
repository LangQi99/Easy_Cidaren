import os
import threading
from contextlib import contextmanager

import requests
from requests import exceptions
from publicInfo.publicInfo import PublicInfo

from decryptencrypt.encrypt_md5 import encrypt_md5

path = os.path.dirname(__file__)
root_path = os.path.dirname(path)

Token = ''
user_age = 'Mozilla/5.0 (Linux; Android 8.1.2; LIO-AN00 Build/LIO-AN00; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/92.0.4515.131 Safari/537.36 MMWEBID/4462 MicroMessenger/8.0.20.2100(0x28001438) Process/toolsmp WeChat/arm64 Weixin Android Tablet NetType/WIFI Language/zh_CN ABI/arm64'
headers = {"Host": "app.vocabgo.com",
           "Accept": "application/json, text/plain, */*",
           "Abc": encrypt_md5(user_age),
           "Authorization-V": "cfcd208495d565ef66e7dff9f98764da",
           "X-Requested-With": "XMLHttpRequest",
           "User-Agent": user_age,
           "Accept-Language": "*",
           "Sec-Fetch-Site": "same-origin",
           "Sec-Fetch-Mode": "cors",
           "Sec-Fetch-Dest": "empty",
           "Referer": "https://app.vocabgo.com/student/",
           "Accept-Encoding": PublicInfo(root_path).accept_encoding
           }

rqs_session = rqs2_session = rqs3_session = class_task_request = rsq_self_built = ''
_session_local = threading.local()


def _create_sessions(token):
    requests.DEFAULT_RETRIES = 5
    session_headers = headers.copy()
    session_headers.update({'Usertoken': token})
    sessions = {}
    sessions['rqs_session'] = requests.session()
    sessions['rqs_session'].headers = session_headers.copy()
    # submit request header
    sessions['rqs2_session'] = requests.session()
    sessions['rqs2_session'].keep_alive = False
    sessions['rqs2_session'].headers = session_headers.copy()
    sessions['rqs2_session'].headers.update(
        {"Authorization-V": "c4ca4238a0b923820dcc509a6f75849b", "Origin": "https://app.vocabgo.com",
         "Content-Type": "application/json", "Content-Length": "393"})
    sessions['rqs3_session'] = requests.session()
    sessions['rqs3_session'].headers = session_headers.copy()
    sessions['rqs3_session'].headers.update(
        {"Origin": "https://app.vocabgo.com", "Content-Type": "application/json", "Content-Length": "460"})
    sessions['class_task_request'] = requests.session()
    sessions['class_task_request'].headers = session_headers.copy()
    # self_built request
    sessions['rsq_self_built'] = requests.session()
    sessions['rsq_self_built'].headers = session_headers.copy()
    sessions['rsq_self_built'].headers.update(
        {"Origin": "https://app.vocabgo.com", "Referer": "https://app.vocabgo.com", "Host": 'resource.vocabgo.com',
         "X-Requested-With": 'com.tencent.mm'})
    sessions['rsq_self_built'].headers.pop('Authorization-V')
    sessions['rsq_self_built'].headers.pop('Abc')
    return sessions


def set_token(token):
    global Token, rqs_session, rqs2_session, rqs3_session, class_task_request, rsq_self_built
    Token = token
    sessions = _create_sessions(token)
    rqs_session = sessions['rqs_session']
    rqs2_session = sessions['rqs2_session']
    rqs3_session = sessions['rqs3_session']
    class_task_request = sessions['class_task_request']
    rsq_self_built = sessions['rsq_self_built']


def get_session(name):
    isolated = getattr(_session_local, 'sessions', None)
    if isolated and name in isolated:
        return isolated[name]
    return globals()[name]


@contextmanager
def isolated_session_context(token=None):
    sessions = _create_sessions(Token if token is None else token)
    previous = getattr(_session_local, 'sessions', None)
    _session_local.sessions = sessions
    try:
        yield
    finally:
        for session in sessions.values():
            session.close()
        if previous is None:
            del _session_local.sessions
        else:
            _session_local.sessions = previous

if __name__ == '__main__':
    path = os.path.dirname(__file__)
    root_path = os.path.dirname(path)
    print(root_path)
    print(PublicInfo(root_path).accept_encoding)
