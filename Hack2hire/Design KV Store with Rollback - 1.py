# https://www.hack2hire.com/question-bank/companies/xai/coding-questions/6920d00b94b324049c3251bc/practice?questionId=6920d07794b324049c3251be


class KeyValueStore:
    def __init__(self):
        self.layers = [{}]  # layers[0] is the global store

    def set(self, key: str, value: str) -> None:
        self.layers[-1][key] = value

    def get(self, key: str) -> str:
        for layer in reversed(self.layers):
            if key in layer:
                value = layer[key]
                return "Not Exist" if value is None else value  # None = deleted
        return "Not Exist"

    def unset(self, key: str) -> None:
        if len(self.layers) == 1:
            self.layers[0].pop(key, None)  # global store never holds None
        else:
            self.layers[-1][key] = None  # tombstone

    def begin(self) -> None:
        self.layers.append({})

    def commit(self) -> None:
        top = self.layers.pop()
        parent = self.layers[-1]
        for key, value in top.items():
            if value is None and len(self.layers) == 1:
                parent.pop(key, None)  # apply deletion to global
            else:
                parent[key] = value  # value or tombstone moves down

    def rollback(self) -> None:
        self.layers.pop()
