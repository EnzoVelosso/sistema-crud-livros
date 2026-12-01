def menu_principal():

    # Carrega o acervo ao iniciar o programa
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
            print("Obrigado por utilizar o Sebo Encontro dos Rios!")
            break

        else:
            print("Opção inválida. Digite uma opção entre 1 e 8.")