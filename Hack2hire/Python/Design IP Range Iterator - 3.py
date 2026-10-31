# https://www.hack2hire.com/question-bank/companies/openai/coding-questions/69a5f7bb3d95612a1782be6a/practice?questionId=6a171a967b0582b3527890e5


def ip_to_int(ip: str) -> int:  # NEW (8 hex segments)
    n = 0
    for part in ip.split("."):
        n = n * 65536 + int(part, 16)
    return n


def int_to_ip(n: int) -> str:  # NEW
    h8 = n % 65536
    n = n // 65536
    h7 = n % 65536
    n = n // 65536
    h6 = n % 65536
    n = n // 65536
    h5 = n % 65536
    n = n // 65536
    h4 = n % 65536
    n = n // 65536
    h3 = n % 65536
    n = n // 65536
    h2 = n % 65536
    n = n // 65536
    h1 = n % 65536
    # :04x formats each number as 4 lowercase hex characters, padded with leading zeros. For example, 10 becomes 000a.
    return f"{h1:04x}.{h2:04x}.{h3:04x}.{h4:04x}.{h5:04x}.{h6:04x}.{h7:04x}.{h8:04x}"


class IPv6Iterator:
    def __init__(self, startIp: str, step: int):
        self.cur = ip_to_int(startIp)
        self.end = 2**128 - 1  # NEW (128-bit max)
        self.step = step

    def hasNext(self) -> bool:
        return self.cur <= self.end

    def next(self) -> str:
        ip = int_to_ip(self.cur)
        self.cur += self.step
        return ip
