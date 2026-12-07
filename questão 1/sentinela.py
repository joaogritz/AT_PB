"""
Uso:
  python sentinela.py --taxa 0.01
  python sentinela.py --id USR-92AC110F --id USR-00000001
"""

import argparse
import os
import sqlite3
import time

from bloom import BloomFilter


def ler_ids(caminho):
    with open(caminho) as f:
        for linha in f:
            if linha.strip():
                yield linha.strip()


def criar_banco(caminho_db, caminho_historico):
    if os.path.exists(caminho_db):
        os.remove(caminho_db)
    con = sqlite3.connect(caminho_db)
    con.execute("CREATE TABLE historico (id TEXT PRIMARY KEY)")
    con.executemany("INSERT OR IGNORE INTO historico VALUES (?)", ((i,) for i in ler_ids(caminho_historico)))
    con.commit()
    con.close()


def executar(historico, consultas, n, taxa, db, saida, relatorio, ids_avulsos=None):
    if n is None:
        n = sum(1 for _ in ler_ids(historico))
    criar_banco(db, historico)
    con = sqlite3.connect(db)

    # 1) Construção do filtro com os registros históricos
    inicio = time.perf_counter()
    filtro = BloomFilter(n, taxa)
    for identificador in ler_ids(historico):
        filtro.adicionar(identificador)
    tempo_construcao = time.perf_counter() - inicio

    # 2) Consultas
    ids = ids_avulsos if ids_avulsos else ler_ids(consultas)
    total = dispensadas = verificacoes = falsos_positivos = 0
    inicio = time.perf_counter()
    with open(saida, "w") as out:
        for identificador in ids:
            total += 1
            classe = filtro.classificar(identificador)
            if classe == "DEFINITIVAMENTE_DESCONHECIDO":
                dispensadas += 1
                resultado = "DISPENSADA"
            else:
                verificacoes += 1
                achou = con.execute("SELECT 1 FROM historico WHERE id = ?", (identificador,)).fetchone()
                if achou:
                    resultado = "ENCONTRADO"
                else:
                    falsos_positivos += 1
                    resultado = "NÃO_ENCONTRADO"
            out.write(f"{identificador}\nClassificação: {classe}\nVerificação definitiva: {resultado}\n\n")
    tempo_consultas = time.perf_counter() - inicio
    con.close()

    desconhecidos = dispensadas + falsos_positivos
    r = {
        "taxa": taxa, "m": filtro.m, "k": filtro.k,
        "memoria_mb": len(filtro.bits) / 1024 / 1024,
        "historico_mb": os.path.getsize(historico) / 1024 / 1024,
        "tempo_construcao": tempo_construcao, "tempo_consultas": tempo_consultas,
        "total": total, "dispensadas": dispensadas, "verificacoes": verificacoes,
        "falsos_positivos": falsos_positivos,
        "taxa_observada": falsos_positivos / desconhecidos if desconhecidos else 0,
    }

    texto = (
        f"=== RELATÓRIO SENTINELA ===\n"
        f"Taxa desejada de alarmes falsos: {r['taxa']:.2%}\n"
        f"Bits do filtro (m): {r['m']}   Funções de hash (k): {r['k']}\n"
        f"Memória do filtro: {r['memoria_mb']:.2f} MB (arquivo histórico: {r['historico_mb']:.2f} MB)\n"
        f"Tempo para processar o histórico: {r['tempo_construcao']:.2f} s\n"
        f"Tempo para executar as consultas: {r['tempo_consultas']:.2f} s\n"
        f"Consultas processadas: {r['total']}\n"
        f"Dispensadas da verificação definitiva: {r['dispensadas']}\n"
        f"Verificações definitivas realizadas: {r['verificacoes']}\n"
        f"Alarmes falsos: {r['falsos_positivos']}\n"
        f"Taxa observada de alarmes falsos: {r['taxa_observada']:.3%}\n"
    )
    print(texto)
    with open(relatorio, "w") as f:
        f.write(texto)
    return r


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--historico", default="dados/historico.txt")
    ap.add_argument("--consultas", default="dados/consultas.txt")
    ap.add_argument("--n", type=int, default=None, help="quantidade esperada de registros (padrão: linhas do histórico)")
    ap.add_argument("--taxa", type=float, default=0.01, help="taxa desejada de alarmes falsos (0.01 = 1%%)")
    ap.add_argument("--db", default="dados/historico.db")
    ap.add_argument("--saida", default="saida.txt")
    ap.add_argument("--relatorio", default="relatorio.txt")
    ap.add_argument("--id", action="append", dest="ids", help="consulta um id avulso (pode repetir)")
    a = ap.parse_args()
    executar(a.historico, a.consultas, a.n, a.taxa, a.db, a.saida, a.relatorio, a.ids)
