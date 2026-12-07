import argparse
import random


def gerar(n, m, caminho, grupos=1, semente=42):
    rnd = random.Random(semente)
    tamanho = n // grupos
    blocos = [(g * tamanho + 1, n if g == grupos - 1 else (g + 1) * tamanho) for g in range(grupos)]

    arestas = []
    for ini, fim in blocos:
        for v in range(ini + 1, fim + 1):
            arestas.append((rnd.randint(ini, v - 1), v))
    while len(arestas) < m:
        ini, fim = rnd.choice(blocos)
        arestas.append((rnd.randint(ini, fim), rnd.randint(ini, fim)))
    rnd.shuffle(arestas)

    with open(caminho, "w") as f:
        f.write(f"{n} {len(arestas)}\n")
        for u, v in arestas:
            f.write(f"{u} {v} {rnd.randint(1, 1000)}\n")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, required=True, help="quantidade de municípios")
    ap.add_argument("--m", type=int, required=True, help="quantidade de conexões")
    ap.add_argument("--grupos", type=int, default=1, help="1 = rede conexa; >1 = rede desconectada")
    ap.add_argument("--semente", type=int, default=42)
    ap.add_argument("--saida", default="rede.txt")
    a = ap.parse_args()
    gerar(a.n, a.m, a.saida, a.grupos, a.semente)
    print(f"{a.saida}: {a.n} municípios, {a.m} conexões, {a.grupos} grupo(s)")
