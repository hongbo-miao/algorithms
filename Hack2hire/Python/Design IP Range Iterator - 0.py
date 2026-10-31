# https://www.hack2hire.com/question-bank/companies/openai/coding-questions/69a5f7bb3d95612a1782be6a/practice?questionId=69a5fdb73d95612a1782be7b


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


class IPv4Iterator:
    def __init__(self, startIp: str):
        self.cur = ip_to_int(startIp)
        self.end = 2**32 - 1

    def hasNext(self) -> bool:
        return self.cur <= self.end

    def next(self) -> str:
        ip = int_to_ip(self.cur)
        self.cur += 1
        return ip
