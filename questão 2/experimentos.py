import os
import time
import tracemalloc

from conecta import ler_rede, kruskal, montar_relatorio, salvar_historico
from gerar_rede import gerar


def processar(entrada, nome):
    n, arestas = ler_rede(entrada)
    resultado, custo, historico, uf = kruskal(n, arestas)
    with open(f"resultados/saida_{nome}.txt", "w", encoding="utf-8") as f:
        f.write(montar_relatorio(n, arestas, resultado, custo, uf))
    salvar_historico(historico, f"resultados/historico_{nome}.txt")
    return n, arestas, resultado, custo, uf


os.makedirs("dados", exist_ok=True)
os.makedirs("resultados", exist_ok=True)
linhas = ["| Cenário | Municípios | Conexões | Tempo (s) | Memória de pico (MB) | Selecionadas | Custo final | Descartadas |",
          "|---|---|---|---|---|---|---|---|"]
comparacao = ["| Cenário | Kruskal com otimizações (s) | Kruskal sem otimizações (s) |", "|---|---|---|"]

for nome, n, m in [("A", 100, 500), ("B", 5_000, 25_000), ("C", 50_000, 250_000)]:
    entrada = f"dados/rede_{nome}.txt"
    gerar(n, m, entrada)

    inicio = time.perf_counter()
    n, arestas, resultado, custo, uf = processar(entrada, nome)
    tempo = time.perf_counter() - inicio

    tracemalloc.start()
    processar(entrada, nome)
    pico = tracemalloc.get_traced_memory()[1] / 1024 / 1024
    tracemalloc.stop()

    linhas.append(f"| {nome} | {n} | {m} | {tempo:.4f} | {pico:.2f} | {len(resultado)} | {custo} | {m - len(resultado)} |")

    tempos = []
    for otimizado in (True, False):
        inicio = time.perf_counter()
        kruskal(n, arestas, otimizado)
        tempos.append(time.perf_counter() - inicio)
    comparacao.append(f"| {nome} | {tempos[0]:.4f} | {tempos[1]:.4f} |")
    print(linhas[-1])

gerar(20, 40, "dados/rede_desconectada.txt", grupos=3)
n, arestas, resultado, custo, uf = processar("dados/rede_desconectada.txt", "desconectada")
situacao = "INVIÁVEL" if uf.grupos > 1 else "CONECTADA"

texto = ("# Resultados\n\n" + "\n".join(linhas) +
         "\n\n## Efeito das otimizações (tempo só do Kruskal)\n\n" + "\n".join(comparacao) +
         f"\n\n## Rede propositalmente desconectada\n\n20 municípios em 3 blocos isolados: "
         f"situação {situacao}, {uf.grupos} grupos isolados (ver resultados/saida_desconectada.txt).\n")
with open("resultados/resultados.md", "w", encoding="utf-8") as f:
    f.write(texto)
print(texto)
