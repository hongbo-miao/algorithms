# https://www.hack2hire.com/question-bank/companies/netflix/coding-questions/68edc9bc5abdefad4f6693fb/practice?questionId=68edc9c15abdefad4f6693fc


class EventLogger:
    def __init__(self, window: int):
        self.window = window
        self.last_print = {}

    def printEvent(self, name: str, timestamp: int) -> str:
        last_print_timestamp = self.last_print.get(name)
        if (
            last_print_timestamp is None
            or timestamp - last_print_timestamp >= self.window
        ):
            self.last_print[name] = timestamp
            return name
        return ""
