from src.app import carregar_dados, salvar_dados
import os

def test_fluxo_salvar_e_carregar():
    materias_teste = ["Python", "Banco de Dados"]
    salvar_dados(materias_teste)
    resultado = carregar_dados()
    assert resultado == materias_teste
    if os.path.exists("estudos.json"):
        os.remove("estudos.json")

def test_carregar_arquivo_inexistente():
    if os.path.exists("estudos.json"):
        os.remove("estudos.json")
    resultado = carregar_dados()
    assert resultado == []

def test_salvar_lista_vazia():
    lista_vazia = []
    salvar_dados(lista_vazia)
    resultado = carregar_dados()
    assert resultado == []
    if os.path.exists("estudos.json"):
        os.remove("estudos.json")