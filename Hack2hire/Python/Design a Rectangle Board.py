# https://www.hack2hire.com/question-bank/companies/openai/coding-questions/6ac93bca339e3a32c154dd1b/practice?questionId=6ac95215339e3a32c154ddc3


class RectangleBoard:
    def __init__(self, width: int, height: int):
        self.rectangle_dict = {}  # id -> (x1, y1, x2, y2)
        self.next_id = 1

    def addRectangle(self, x1: int, y1: int, x2: int, y2: int) -> int:
        id = self.next_id
        self.next_id += 1
        self.rectangle_dict[id] = (x1, y1, x2, y2)
        return id

    def removeRectangle(self, id: int) -> bool:
        return self.rectangle_dict.pop(id, None) is not None

    def getAt(self, x: int, y: int) -> int:
        # Highest id = most recently created = on top.
        for id in sorted(self.rectangle_dict, reverse=True):
            x1, y1, x2, y2 = self.rectangle_dict[id]
            if x1 <= x <= x2 and y1 <= y <= y2:
                return id
        return -1
