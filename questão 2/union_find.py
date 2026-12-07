class UnionFind:
    def __init__(self, n, otimizado=True):
        self.pai = list(range(n + 1))
        self.rank = [0] * (n + 1)
        self.grupos = n 
        self.otimizado = otimizado

    def find(self, x):
        while self.pai[x] != x:
            if self.otimizado:
                self.pai[x] = self.pai[self.pai[x]] 
            x = self.pai[x]
        return x

    def union(self, x, y):
        raiz_x, raiz_y = self.find(x), self.find(y)
        if raiz_x == raiz_y:
            return False 
        if self.otimizado and self.rank[raiz_x] < self.rank[raiz_y]:
            raiz_x, raiz_y = raiz_y, raiz_x 
        self.pai[raiz_y] = raiz_x
        if self.otimizado and self.rank[raiz_x] == self.rank[raiz_y]:
            self.rank[raiz_x] += 1
        self.grupos -= 1
        return True
