# Operação Sentinela: Filtro de Bloom

Camada de verificação preliminar que classifica cada identificador como **DEFINITIVAMENTE_DESCONHECIDO**
(e por isso dispensa a consulta ao banco) ou **POSSIVELMENTE_CONHECIDO** (e por isso vai para a verificação definitiva no SQLite).
O Filtro de Bloom foi implementado do zero.

## Requisitos

Python 3.8 ou mais novo. Só usa a biblioteca padrão, então não precisa instalar nada.

## Arquivos

| Arquivo | O que faz |
|---|---|
| `bloom.py` | Filtro de Bloom: dimensionamento, inserção e consulta |
| `sentinela.py` | Programa principal: monta o filtro e o banco, processa as consultas e gera o relatório |
| `gerar_dados.py` | Gera `dados/historico.txt` e `dados/consultas.txt` |
| `experimentos.py` | Roda as configurações A (5%), B (1%) e C (0,1%) |
| `relatorio_tecnico.pdf` | Relatório técnico |

## Como executar

```bash
python gerar_dados.py                      # 2.000.000 de registros históricos e 500.000 consultas
python sentinela.py --taxa 0.01            # uma configuração (consulta em lote, a partir do arquivo)
python sentinela.py --id USR-92AC110F      # consulta individual
python experimentos.py                     # as três configurações -> resultados/resultados.md
```

Parâmetros de `sentinela.py` (nada precisa ser alterado no código):

| Parâmetro | Padrão | Descrição |
|---|---|---|
| `--historico` | `dados/historico.txt` | arquivo com os identificadores históricos |
| `--consultas` | `dados/consultas.txt` | arquivo com os identificadores a consultar |
| `--n` | linhas do histórico | quantidade esperada de registros |
| `--taxa` | `0.01` | taxa desejada de alarmes falsos |
| `--db` | `dados/historico.db` | banco SQLite (recriado a cada execução a partir do histórico) |
| `--saida` | `saida.txt` | classificação de cada consulta |
| `--relatorio` | `relatorio.txt` | relatório de métricas |
| `--id` | | consulta um id avulso (pode repetir) |

Para usar outros arquivos, basta passar `--historico` e `--consultas`; o banco e o `--n` se ajustam sozinhos.

## Resultados (2.000.000 de registros e 500.000 consultas, sendo 50% conhecidas)

| Config | Taxa desejada | k | Memória do filtro | Construção | Consultas | Dispensadas | Verificações | Alarmes falsos | Taxa observada |
|---|---|---|---|---|---|---|---|---|---|
| A | 5% | 4 | 1,49 MB | 7,96 s | 3,86 s | 237.512 | 262.488 | 12.488 | 4,995% |
| B | 1% | 7 | 2,29 MB | 14,20 s | 4,32 s | 247.491 | 252.509 | 2.509 | 1,004% |
| C | 0,1% | 10 | 3,43 MB | 21,02 s | 5,60 s | 249.742 | 250.258 | 258 | 0,103% |
