import os

from sentinela import executar

os.makedirs("resultados", exist_ok=True)
linhas = ["| Config | Taxa desejada | k | Memória (MB) | Construção (s) | Consultas (s) | "
          "Dispensadas | Verificações | Alarmes falsos | Taxa observada |",
          "|---|---|---|---|---|---|---|---|---|---|"]

for nome, taxa in [("A", 0.05), ("B", 0.01), ("C", 0.001)]:
    print(f"--- Configuração {nome} ---")
    r = executar("dados/historico.txt", "dados/consultas.txt", 2_000_000, taxa, "dados/historico.db",
                 f"resultados/saida_{nome}.txt", f"resultados/relatorio_{nome}.txt")
    linhas.append(f"| {nome} | {taxa:.1%} | {r['k']} | {r['memoria_mb']:.2f} | {r['tempo_construcao']:.2f} | "
                  f"{r['tempo_consultas']:.2f} | {r['dispensadas']} | {r['verificacoes']} | "
                  f"{r['falsos_positivos']} | {r['taxa_observada']:.3%} |")

with open("resultados/resultados.md", "w") as f:
    f.write("\n".join(linhas) + "\n")
print("\n".join(linhas))
