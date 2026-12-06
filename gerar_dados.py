"""
Uso:
  python gerar_dados.py --historico 2000000 --consultas 500000 --fracao-conhecidos 0.5

  em caso de querer usar arquivos personalizados:
  python sentinela.py --historico meus_dados/hist.txt --consultas meus_dados/cons.txt --n 2000000 --taxa 0.01
"""

import argparse
import os
import random


def formatar(numero):
    return f"USR-{numero:08X}"


def main():
    ap = argparse.ArgumentParser(description="Gera dados de teste para a Sentinela")
    ap.add_argument("--historico", type=int, default=2_000_000, help="qtd de ids no histórico")
    ap.add_argument("--consultas", type=int, default=500_000, help="qtd de consultas")
    ap.add_argument("--fracao-conhecidos", type=float, default=0.5,
                    help="fração das consultas que existe no histórico (0 a 1)")
    ap.add_argument("--semente", type=int, default=42, help="semente aleatória (reprodutível)")
    ap.add_argument("--saida-historico", default="dados/historico.txt")
    ap.add_argument("--saida-consultas", default="dados/consultas.txt")
    args = ap.parse_args()

    os.makedirs(os.path.dirname(args.saida_historico) or ".", exist_ok=True)
    rnd = random.Random(args.semente)
    n_conhecidos = int(args.consultas * args.fracao_conhecidos)
    n_desconhecidos = args.consultas - n_conhecidos

    # Sorteia números distintos de 32 bits: os primeiros vão para o histórico,
    # os restantes são garantidamente desconhecidos.
    numeros = rnd.sample(range(2 ** 32), args.historico + n_desconhecidos)
    historico = numeros[:args.historico]
    desconhecidos = numeros[args.historico:]

    with open(args.saida_historico, "w") as f:
        for n in historico:
            f.write(formatar(n) + "\n")

    consultas = rnd.sample(historico, n_conhecidos) + desconhecidos
    rnd.shuffle(consultas)
    with open(args.saida_consultas, "w") as f:
        for n in consultas:
            f.write(formatar(n) + "\n")

    print(f"{args.saida_historico}: {args.historico} ids")
    print(f"{args.saida_consultas}: {args.consultas} ids "
          f"({n_conhecidos} conhecidos, {n_desconhecidos} desconhecidos)")


if __name__ == "__main__":
    main()
