import json
import os

ARQUIVO_DADOS = "estudos.json"


def carregar_dados():
    if not os.path.exists(ARQUIVO_DADOS):
        return []
    with open(ARQUIVO_DADOS, 'r') as f:
        return json.load(f)


def salvar_dados(dados):
    with open(ARQUIVO_DADOS, 'w') as f:
        json.dump(dados, f)


def main():
    estudos = carregar_dados()

    while True:
        print("\n1. Adicionar Matéria")
        print("2. Ver lista")
        print("3. Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            materia = input("Qual o nome da matéria que você estudou? ")
            estudos.append(materia)
            salvar_dados(estudos)
        elif opcao == "2":
            print("\nSua lista de estudos:")
            for item in estudos:
                print(f"- {item}")
        elif opcao == "3":
            print("Até logo!")
            break
        else:
            print("Escolha uma opção válida!")


if __name__ == '__main__':
    main()
