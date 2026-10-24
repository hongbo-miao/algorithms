# https://www.hack2hire.com/question-bank/companies/openai/coding-questions/69a5f7bb3d95612a1782be6a/practice?questionId=69a6011f3d95612a1782be88


def ip_to_int(ip: str) -> int:
    n = 0
    for part in ip.split("."):
        n = n * 256 + int(part)
    return n


def int_to_ip(n: int) -> str:
    d = n % 256
    n = n // 256
    c = n % 256
    n = n // 256
    b = n % 256
    n = n // 256
    a = n % 256
    return f"{a}.{b}.{c}.{d}"


class ReverseIPv4Iterator:  # NEW (renamed)
    def __init__(self, endIp: str, step: int):  # NEW (step param)
        self.cur = ip_to_int(endIp)
        self.end = 0  # NEW (lower bound)
        self.step = step  # NEW

    def hasNext(self) -> bool:
        return self.cur >= self.end  # NEW (>= instead of <=)

    def next(self) -> str:
        ip = int_to_ip(self.cur)
        self.cur -= self.step  # NEW (subtract step)
        return ip
