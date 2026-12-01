from arquivos import ler_livros

from crud import (
    cadastrar_livros,
    mostrar_livros,
    consultar_livros,
    modificar_livro,
    registrar_venda,
    excluir_livro,
    relatorio_estoque,
    relatorio_genero,
    relatorio_total
)

def menu_relatorios():
    """Exibe o submenu de relatórios do sistema."""

    while True:
        print("\n======== RELATÓRIOS ========")
        print("1 - Livros com estoque baixo")
        print("2 - Quantidade de títulos por gênero")
        print("3 - Valor total do acervo")
        print("4 - Voltar ao menu principal")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            relatorio_estoque()
        elif opcao == "2":
            relatorio_genero()
        elif opcao == "3":
            relatorio_total()
        elif opcao == "4":
            break
        else:
            print("Opção inválida. Tente novamente.")


def menu_principal():
    """Controla o menu principal e a execução do sistema."""

    # Carrega os dados ao iniciar o programa
    ler_livros()

    while True:
        print("\n======== SEBO ENCONTRO DOS RIOS ========")
        print("1 - Cadastrar livro")
        print("2 - Listar livros")
        print("3 - Consultar livro")
        print("4 - Editar livro")
        print("5 - Registrar venda")
        print("6 - Excluir livro")
        print("7 - Relatórios")
        print("8 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_livros()

        elif opcao == "2":
            mostrar_livros()
        elif opcao == "3":
            consultar_livros()
        elif opcao == "4":
            modificar_livro()
        elif opcao == "5":
            registrar_venda()
        elif opcao == "6":
            excluir_livro()
        elif opcao == "7":
            menu_relatorios()
        elif opcao == "8":
            print("\nObrigado por utilizar o Sebo Encontro dos Rios!")
            break
        else:
            print("Opção inválida. Digite uma opção entre 1 e 8.")

if __name__ == "__main__":
    menu_principal()