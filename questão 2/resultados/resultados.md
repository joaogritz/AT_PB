# Resultados

| Cenário | Municípios | Conexões | Tempo (s) | Memória de pico (MB) | Selecionadas | Custo final | Descartadas |
|---|---|---|---|---|---|---|---|
| A | 100 | 500 | 0.0008 | 0.09 | 99 | 11793 | 401 |
| B | 5000 | 25000 | 0.0469 | 5.43 | 4999 | 611277 | 20001 |
| C | 50000 | 250000 | 0.6315 | 55.21 | 49999 | 5992530 | 200001 |

## Efeito das otimizações (tempo só do Kruskal)

| Cenário | Kruskal com otimizações (s) | Kruskal sem otimizações (s) |
|---|---|---|
| A | 0.0002 | 0.0002 |
| B | 0.0264 | 0.7769 |
| C | 0.4431 | 114.9890 |

## Rede propositalmente desconectada

20 municípios em 3 blocos isolados: situação INVIÁVEL, 3 grupos isolados (ver resultados/saida_desconectada.txt).
