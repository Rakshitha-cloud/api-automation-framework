import requests
from urllib.parse import urljoin


class APIClient:
    def __init__(self, base_url, headers=None, timeout=10, debug=False):
        self.base_url = base_url
        self.session = requests.Session()
        if headers:
            self.session.headers.update(headers)
        self.timeout = timeout
        self.debug = debug

    def _url(self, path):
        full_url = urljoin(self.base_url, path)
        if self.debug:
            print(f"[DEBUG] Constructed URL: {full_url}")
        return full_url

    def get(self, path, params=None, **kwargs):
        url = self._url(path)
        if self.debug:
            print(f"[DEBUG] GET {url} | params={params}")
        response = self.session.get(
            url, params=params, timeout=self.timeout, **kwargs)
        if self.debug:
            print(
                f"[DEBUG] Response: {response.status_code} | {response.text}")
        return response

    def post(self, path, json=None, **kwargs):
        url = self._url(path)
        if self.debug:
            print(f"[DEBUG] POST {url} | json={json}")
        response = self.session.post(
            url, json=json, timeout=self.timeout, **kwargs)
        if self.debug:
            print(
                f"[DEBUG] Response: {response.status_code} | {response.text}")
        return response

    def close(self):
        if self.debug:
            print("[DEBUG] Closing session")
        self.session.close()
