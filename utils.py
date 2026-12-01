def obter_texto(mensagem):
    while True:
        texto = input(mensagem).strip()

        if texto != "":
            return texto
        elif texto == "":
            print("Digite algo.")

def obter_isbn(isbns_cadastrados, isbn_atual = None):
    while True:
        isbn = input("Digite o ISBN do livro: ").strip()

        if isbn == "" and isbn_atual is not None:
            return isbn_atual

        if len(isbn) != 13:
            print("O ISBN tem que possuir 13 dígitos")

        elif isbn in isbns_cadastrados:
            print("O ISBN já está cadastrado")
        else: return isbn 

def obter_preco(preco_atual = None):
    while True:
        entrada = input("Digite o preço do livro: ").strip()

        if entrada == "" and preco_atual is not None:
            return preco_atual
        try:
            preco = float(entrada)
            
            if preco > 0:
                return preco 
            elif preco < 0:
                print("O preço deve ser positivo.")
            else:
                print("O preço deve ser maior que zero.")
        except ValueError:
            print("Digite um valor válido.")  

def obter_quantidade(quantidade_atual = None):
    while True:
        entrada = input("Digite a quantidade de livros: ").strip()

        if entrada == "" and quantidade_atual is not None:
            return quantidade_atual
        try:
            quantidade = int(entrada)

            if quantidade >= 0:
                return quantidade    
            elif quantidade < 0:
                print("A quantidade deve ser positiva.")

        except ValueError:
            print("Digite um valor válido.")     

def obter_opcao(opcoes,opcao_atual = None):
        while True:
            numero = 1 
            for opcao in opcoes:
                print(f"{numero} - {opcao}")
                numero = numero + 1

            escolha = input("Digite o número da opção: ").strip()
            
            if escolha == "" and opcao_atual is not None:
                return opcao_atual

            try:
                escolha = int(escolha)
                if escolha >= 1 and escolha <= len(opcoes):
                    return opcoes[escolha - 1]

                else:
                    print("opção inválida.")
            except ValueError:
                print("Digite um numero válido.")

                