import argparse

from union_find import UnionFind


def ler_rede(caminho):
    # Lê todos os números do arquivo, ignorando linhas em branco e espaços extras
    with open(caminho) as f:
        numeros = list(map(int, f.read().split()))
    n, m = numeros[0], numeros[1]
    arestas = []
    for i in range(2, 2 + 3 * m, 3):
        u, v, w = numeros[i], numeros[i + 1], numeros[i + 2]
        arestas.append([w, u, v])               # custo primeiro, para ordenar por ele
    return n, arestas


def kruskal(n, arestas, otimizado=True):
    uf = UnionFind(n, otimizado)
    resultado, historico = [], []
    custo_total = 0

    for w, u, v in sorted(arestas):             # da conexão mais barata para a mais cara
        # Laços (u == v) e conexões duplicadas são descartados aqui mesmo:
        # nos dois casos u e v já estão no mesmo grupo, então o union devolve False.
        if uf.union(u, v):
            resultado.append([w, u, v])
            custo_total += w
            historico.append([u, v, w, uf.grupos])
            if len(resultado) == n - 1:
                break

    return resultado, custo_total, historico, uf


def grupos_isolados(n, uf):
    grupos = {}
    for municipio in range(1, n + 1):
        grupos.setdefault(uf.find(municipio), []).append(municipio)
    return list(grupos.values())


def montar_relatorio(n, arestas, resultado, custo_total, uf):
    linhas = ["=== CONECTA BRASIL ===", "",
              f"Municípios analisados: {n}",
              f"Conexões disponíveis: {len(arestas)}", "",
              "Conexões selecionadas:", ""]
    linhas += [f"{u} - {v} | Custo: {w}" for w, u, v in resultado]
    linhas += ["", "----------------------------", "",
               f"Total de conexões: {len(resultado)}",
               f"Custo total: {custo_total}", ""]

    if uf.grupos == 1:
        custo_todas = sum(a[0] for a in arestas)
        economia = custo_todas - custo_total
        percentual = f"{economia / custo_todas * 100 if custo_todas else 0:.2f}".replace(".", ",")
        linhas += [f"Custo de todas as conexões: {custo_todas}",
                   f"Economia obtida: {economia}",
                   f"Economia percentual: {percentual}%", "",
                   "Situação: REDE COMPLETAMENTE CONECTADA"]
    else:
        linhas += ["Situação: PROJETO INVIÁVEL",
                   f"Não é possível conectar todos os municípios. Grupos isolados: {uf.grupos}", ""]
        for i, grupo in enumerate(grupos_isolados(n, uf), 1):
            linhas.append(f"Grupo {i}: {', '.join(map(str, grupo))}")
    return "\n".join(linhas)


def salvar_historico(historico, caminho):
    with open(caminho, "w", encoding="utf-8") as f:
        for u, v, w, grupos in historico:
            f.write(f"Conexão: {u} - {v}\nCusto: {w}\nGrupos independentes restantes: {grupos}\n\n")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--entrada", default="rede.txt")
    ap.add_argument("--historico", default="historico.txt")
    ap.add_argument("--consulta", nargs=2, type=int, action="append", metavar=("A", "B"),
                    help="verifica se os municípios A e B estão conectados (pode repetir)")
    a = ap.parse_args()

    n, arestas = ler_rede(a.entrada)
    resultado, custo_total, historico, uf = kruskal(n, arestas)
    print(montar_relatorio(n, arestas, resultado, custo_total, uf))
    salvar_historico(historico, a.historico)

    for x, y in a.consulta or []:
        status = "CONECTADOS" if uf.find(x) == uf.find(y) else "NÃO CONECTADOS"
        print(f"\nConsulta: municípios {x} e {y} -> {status}")
