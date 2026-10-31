# https://www.hack2hire.com/question-bank/companies/openai/coding-questions/69a5f7bb3d95612a1782be6a/practice?questionId=69a607ac3d95612a1782be9b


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


class CIDRIterator:  # NEW (renamed)
    def __init__(self, cidr: str, step: int):  # NEW
        ip_text, prefix_text = cidr.split("/")   # "192.168.1.0/28" -> "192.168.1.0", "28"
        prefix = int(prefix_text)                # 28

        host_bits = 32 - prefix                  # bits that are free to change: 4
        block_size = 2 ** host_bits              # how many addresses in the block: 16

        ip_number = ip_to_int(ip_text)           # the IP as one big number

        # Round down to the nearest multiple of block_size.
        # That gives the first address of the block (the network address).
        self.cur = ip_number - (ip_number % block_size)

        self.end = self.cur + block_size - 1     # last address in the block
        self.step = step

    def hasNext(self) -> bool:
        return self.cur <= self.end

    def next(self) -> str:
        ip = int_to_ip(self.cur)
        self.cur += self.step  # NEW (step instead of 1)
        return ip
