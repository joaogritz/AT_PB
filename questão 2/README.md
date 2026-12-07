# Operação Conecta Brasil: árvore geradora mínima (Kruskal + Union-Find)

Escolhe as conexões de fibra que ligam todos os municípios com o menor custo total, ou informa que o projeto é inviável.
O Kruskal e o Union-Find foram implementados do zero. Só usa a biblioteca padrão do Python 3.

## Arquivos

| Arquivo | O que faz |
|---|---|
| `union_find.py` | Estrutura que controla os grupos de municípios (`find` e `union`, com união por rank e compressão de caminho) |
| `conecta.py` | Programa principal: lê a rede, roda o Kruskal, mostra o relatório e gera `historico.txt` |
| `gerar_rede.py` | Gera redes aleatórias no formato do enunciado (conexas ou propositalmente desconectadas) |
| `experimentos.py` | Roda os cenários A, B e C, o teste da rede desconectada e a comparação com/sem otimizações |
| `rede.txt` | Exemplo do enunciado |
| `relatorio_tecnico.pdf` | Relatório técnico |

## Como executar

```bash
python conecta.py                                   # usa rede.txt e gera historico.txt
python conecta.py --entrada minha_rede.txt          # outro arquivo de entrada
python conecta.py --consulta 1 7 --consulta 2 5     # consulta se dois municípios estão conectados
python gerar_rede.py --n 5000 --m 25000 --saida rede_B.txt
python gerar_rede.py --n 20 --m 40 --grupos 3 --saida rede_desconectada.txt
python experimentos.py                              # leva uns 2 minutos (a versão sem otimizações é lenta de propósito)
```

## Resultados

| Cenário | Municípios | Conexões | Tempo | Memória de pico | Selecionadas | Custo final | Descartadas |
|---|---|---|---|---|---|---|---|
| A | 100 | 500 | 0,0008 s | 0,09 MB | 99 | 11.793 | 401 |
| B | 5.000 | 25.000 | 0,047 s | 5,43 MB | 4.999 | 611.277 | 20.001 |
| C | 50.000 | 250.000 | 0,63 s | 55,21 MB | 49.999 | 5.992.530 | 200.001 |

Kruskal sem as otimizações do Union-Find no cenário C: 115 s (contra 0,44 s com elas).
