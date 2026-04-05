# Gerenciador de Estudos 📚

Este projeto é uma aplicação de linha de comando (CLI) desenvolvida para o **BootCamp: Entrega Inicial**. O objetivo é oferecer uma ferramenta técnica e organizada para auxiliar na gestão de rotinas acadêmicas.

## 1. Descrição do Problema Real
Muitos estudantes enfrentam dificuldades em manter uma rotina consistente de estudos por falta de um registro simples e centralizado do que já foi revisado. A desorganização gera carga mental excessiva e dificulta o progresso no aprendizado.

## 2. Proposta da Solução
A aplicação permite o registro sistemático de matérias estudadas, oferecendo uma interface direta para adição e visualização de itens. Os dados são persistidos localmente em formato JSON, garantindo que o histórico do aluno seja mantido entre as sessões de uso.

## 3. Público-Alvo
Estudantes de diversos níveis e pessoas que necessitam de uma ferramenta leve e funcional para monitorar seu progresso diário.

## 4. Funcionalidades Principais
* **Adicionar Matéria**: Registro de novos tópicos estudados.
* **Ver Lista**: Visualização completa do histórico de estudos.
* **Persistência**: Salvamento automático para evitar perda de dados.

## 5. Tecnologias Utilizadas
* **Linguagem**: Python 3.11+.
* **Formato de Dados**: JSON.
* **Testes Automatizados**: Pytest.
* **Linting/Análise Estática**: Flake8.

## 6. Instruções de Instalação e Execução
1. **Instalação de Dependências**:
   ```bash
   pip install -r requirements.txt
    ```
2. Execução da Aplicação:
    ```bash
    python src/app.py
    ```
## 7. Instruções para Testes e Qualidade (Lint)
Para validar o funcionamento e a padronização do código conforme as exigências técnicas:
1. **Rodar Testes Automatizados:**    
    ```bash
    python -m pytest
    ```
2. **Rodar Análise Estática (Linting):**
    ```bash
    flake8 src/
    ```
## 8. Versionamento Semântico
Este projeto utiliza o padrão MAJOR.MINOR.PATCH.
* **Versão Atual**: 1.0.0.

## 9. Autor
* **Nome**: Davi Veras Gonçalves do Nascimento.
* **Projeto**: Gerenciador de Estudos.
* **Repositório**: https://github.com/D4viVeras.