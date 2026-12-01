import json

def ler_livros():
    """Lê e retorna a lista de livros armazenados no arquivo JSON.
    Caso o arquivo ainda não exista, exibe um aviso e retorna uma 
    lista vazia para evitar falhas na execução do programa.
    Return:
        list: Uma lista contendo os livros cadastrados, ou uma lista vazia
        caso o arquivo não seja encontrado.
    """
    try:
        with open("dados/acervo.json","r", encoding = "utf-8") as arquivo:
            livros = json.load(arquivo)
        return livros
    except FileNotFoundError:
        print("Arquivo não encontrado")
        return []

def adicionar_livros(novo_livro):
    """Adiciona um novo livro ao acervo e salva a atualização no arquivo JSON.
    Carrega os livros já existentes usando `ler_livros()`, insere o novo
    registro ao final da lista e sobrescreve o arquivo 'dados/acervo.json'.
    """
    livros = ler_livros()
    livros.append(novo_livro)
    try:
        with open("dados/acervo.json", "w", encoding = "utf-8") as arquivo:
            json.dump(livros, arquivo)
    except:        
        print("Erro ao salvar o arquivo.")

def salvar_livros(livros):
    """Sobrescreve o arquivo JSON com a lista completa de livros fornecida.
    Útil para persistir alterações após editar ou remover registros da lista
    em memória.
    """
    try:
        with open("dados/acervo.json","w", encoding="utf-8") as arquivo:
            json.dump(livros, arquivo)

    except:
        print("Erro!!")