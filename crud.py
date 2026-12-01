from utils import (
    obter_texto,
    obter_isbn,
    obter_opcao,
    obter_preco,
    obter_quantidade,
)
from dados import GENEROS, ESTADOS
from arquivos import ler_livros, adicionar_livros, salvar_livros

def cadastrar_livros():
    livros_existentes = ler_livros()

    isbn_cadastrados = {
    livro["isbn"] for livro in livros_existentes
    }

    titulo = obter_texto("Digite o título: ")
    autor = obter_texto("Digite o autor: ")
    isbn = obter_isbn(isbn_cadastrados)
    genero = obter_opcao(GENEROS)
    estado = obter_opcao(ESTADOS)
    preco = obter_preco()
    quantidade = obter_quantidade()

    codigo = 1

    for livro in livros_existentes:
        if livro["codigo"] >= codigo:
            codigo = livro["codigo"] + 1


    novo_livro = {
        "codigo": codigo,
        "titulo": titulo,
        "autor": autor,
        "isbn": isbn,
        "genero": genero,
        "estado": estado,
        "preco": preco,
        "quantidade": quantidade
    }

    adicionar_livros(novo_livro)

    print("Livro cadastrado com sucesso!")
    print("Código:", codigo)

def mostrar_livros ():
    livros = ler_livros()
    if not livros:
        print("O acervo está vazio.")
        return

    print("======== ACERVO DE LIVROS ========\n")
    print(
        f"{'CÓDIGO':<8}"
        f"{'TÍTULO':<28}"
        f"{'AUTOR':<25}"
        f"{'GÊNERO':<15}"
        f"{'PREÇO (R$)':>10}"
        f"{'QTD':>6}"
        )

def consultar_livros():
    livros = ler_livros()

    if not livros:
        print("O acervo está vazio.")
        return

    busca = obter_texto("Digite o código ou trecho do título: ").lower()

    livros_encontrados = []

    for livro in livros:
        codigo = str(livro["codigo"])
        titulo = livro["titulo"].lower()

        if busca == codigo or busca in titulo:
            livros_encontrados.append(livro)

    if not livros_encontrados:
        print("Nenhum livro encontrado.")
        return

    for livro in livros_encontrados:
        print("RESULTADO DA PROCURA:\n")
        print("Código:", livro["codigo"])
        print("Título:", livro["titulo"])
        print("Autor:", livro["autor"])
        print("Gênero:", livro["genero"])
        print("Preço: R$", livro["preco"])
        print("Qauantidade:", livro["quantidade"])

def modificar_livro():
    livros = ler_livros()

    if not livros:
        print("O acervo está vazio.")
        return
    
    #TESTE
    print("\nLivros encontrados pelo programa:")

    for livro in livros:
        print("Código:", livro["codigo"], "| Título:", livro["titulo"])

    try:
        codigo = int(input("Digite o código do livro: "))

    except ValueError:
        print("Digite um código válido.")
        return

    livro_encontrado = None

    for livro in livros:
        if livro["codigo"] == codigo:
            livro_encontrado = livro
            break

    if livro_encontrado is None:
        print("Não existe este livro nos dados.")
        return

    print("======= DADOS DO LIVRO =======")

    for chave, valor in livro_encontrado.items():
        print(f"{chave}: {valor}")

    # ALTERAÇÕES - TITULO
    novo_titulo = input("Digite o novo título (Enter para manter): ").strip()

    # ALTERAÇÕES - AUTOR
    if novo_titulo != "":
        livro_encontrado["titulo"] = novo_titulo

    novo_autor = input("Digite o novo autor (Enter para manter): ").strip()

    if novo_autor != "":
        livro_encontrado["autor"] = novo_autor

    # ALTERAÇÃO - ISBN
    isbns_existentes = {
        livro["isbn"] for livro in livros
        if livro["codigo"] != codigo
    }
    isbn_atualizado = obter_isbn(isbns_existentes,livro_encontrado["isbn"])
    livro_encontrado["isbn"] = isbn_atualizado

    # ALTERAÇÃO - GÊNERO
    genero_atualizado = obter_opcao(GENEROS,livro_encontrado["genero"])
    livro_encontrado["genero"] = genero_atualizado

    # Alteração do estado
    estado_atualizado = obter_opcao(ESTADOS,livro_encontrado["estado"])

    # ALTERAÇÃO - PREÇO
    preco_atualizado = obter_preco(livro_encontrado["preco"])
    livro_encontrado["preco"] = preco_atualizado

    # ALTERAÇÃO - QUANTIDADE
    quantidade_atualizada = obter_quantidade(livro_encontrado["quantidade"])
    livro_encontrado["quantidade"] = quantidade_atualizada

    #salvar alteração
    if salvar_livros(livros):
        print("Livro atualizado!")
    else:
        print("não foi possivel modificar o livro.")