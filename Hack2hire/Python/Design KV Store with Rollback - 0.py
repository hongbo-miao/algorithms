# https://www.hack2hire.com/question-bank/companies/xai/coding-questions/6920d00b94b324049c3251bc/practice?questionId=6920d01494b324049c3251bd


class KeyValueStore:
    def __init__(self):
        self.store = {}

    def set(self, key: str, value: str) -> None:
        self.store[key] = value

    def get(self, key: str) -> str:
        return self.store.get(key, "Not Exist")

    def unset(self, key: str) -> None:
        self.store.pop(key, None)
