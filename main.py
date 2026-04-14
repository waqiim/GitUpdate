import requests


class GitUpdate:
    def __init__(self, owner : str, repo : str, token : str):
        self._token = token
        self._owner = owner
        self._repo = repo

        self._url = f"https://api.github.com/repos/{self._owner}/{self._repo}/releases/latest"

        self._headers = {"Authorization" : f"token {self._TOKEN}"}

        self.state = ""
        self.progress = 0

    def update(self, exception : list = None):
        pass