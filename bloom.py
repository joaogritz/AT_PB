import hashlib
import math


class BloomFilter:
    def __init__(self, n, p):
        # n = quantidade esperada de registros, p = taxa desejada de falsos positivos
        self.m = math.ceil(-n * math.log(p) / (math.log(2) ** 2))   # quantidade de bits
        self.k = round((self.m / n) * math.log(2))                  # quantidade de hashes
        self.bits = bytearray(math.ceil(self.m / 8))                # 8 bits por byte

    def _posicoes(self, item):
        for i in range(self.k):
            h = hashlib.md5(f"{i}:{item}".encode()).digest()
            yield int.from_bytes(h, "big") % self.m

    def adicionar(self, item):
        for pos in self._posicoes(item):
            self.bits[pos // 8] |= 1 << (pos % 8)          # liga o bit

    def contem(self, item):
        for pos in self._posicoes(item):
            if not self.bits[pos // 8] & (1 << (pos % 8)):  # achou um bit 0
                return False
        return True

    def classificar(self, item):
        return "POSSIVELMENTE_CONHECIDO" if self.contem(item) else "DEFINITIVAMENTE_DESCONHECIDO"
