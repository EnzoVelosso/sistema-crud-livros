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
    """Solicita os dados de um novo livro, valida as entradas e o salva no acervo.
    Carrega os livros existentes para evitar duplicidade de ISBN e gerar
    automaticamente um código sequencial único. Em seguida, coleta título,
    autor, ISBN, gênero, estado, preço e quantidade por meio das funções
    auxiliares de validação e persiste o novo registro via `adicionar_livros()`.
    """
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
    """Exibe todos os livros cadastrados no acervo em formato de tabela no terminal.
    Carrega os registros com `ler_livros()`. Caso o acervo esteja vazio,
    informa o usuário e encerra a exibição.
    """
    livros = ler_livros()
    if not livros:
        print("O acervo está vazio.")
        return

    print("\n======== ACERVO DE LIVROS ========\n")

    print(
        f"{'CÓDIGO':<8}"
        f"{'TÍTULO':<28}"
        f"{'AUTOR':<25}"
        f"{'GÊNERO':<15}"
        f"{'PREÇO (R$)':>10}"
        f"{'QTD':>6}"
    )

    print("-" * 92)

    for livro in livros:
        titulo = livro["titulo"]

        if len(titulo) > 25:
            titulo = titulo[:25] + "..."

        print(
            f"{livro['codigo']:<8}"
            f"{titulo:<28}"
            f"{livro['autor']:<25}"
            f"{livro['genero']:<15}"
            f"{livro['preco']:>10.2f}"
            f"{livro['quantidade']:>6}"
        )
def consultar_livros():
    """Busca e exibe livros do acervo pelo código exato ou por trecho do título.
    Solicita um termo de pesquisa ao usuário e percorre o acervo 
    comparando com o código ou substrings do título. Exibe os
    detalhes completos de todas as correspondências encontradas.
    """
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
    """Permite editar os dados de um livro existente identificado pelo código.
    Lista os códigos e títulos disponíveis, solicita o código do livro alvo
    e exibe seus dados atuais. Permite alterar título, autor, ISBN , gênero, 
    estado, preço e quantidade,mantendo os valores atuais caso o usuário 
    pressione Enter, e salva as alterações com `salvar_livros()`.
    """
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

def registrar_venda():
    """Registra a venda de exemplares de um livro e dá baixa no estoque.
    Localiza o livro pelo código, valida se a quantidade vendida é positiva
    e não ultrapassa o estoque disponível, calcula o valor total (aplicando
    20% de desconto caso o estado do livro seja 'Regular') e atualiza o
    arquivo por meio de `salvar_livros()`.
    """
    acervo=ler_livros()

    if not acervo:
        print("O acervo está vazio")
        return
    try:
        codigo_livro=int(input("Digite o código do livro:"))
    except ValueError:
        print("Digite um código válido.")
        return

    livro_localizado=None

    for livro_atual in acervo:
        if livro_atual["codigo"] == codigo_livro:
            livro_localizado = livro_atual
            break

    if livro_localizado is None:
        print("Livro não encontrado.")
        return

    # Exibição das informações
    print("\n===== LIVRO LOCALIZADO =====")
    print("Título:", livro_localizado["titulo"])
    print("Preço: R$", livro_localizado["preco"])
    print("Estoque:", livro_localizado["quantidade"])
    print("Estado:", livro_localizado["estado"])

    while True:
        try:
            quantidade_vendida = int(input("Digite a quantidade vedida: "))
            if quantidade_vendida <= 0:
                print("A quantidade deve ser maior que zero")
            elif quantidade_vendida > livro_localizado["quantidade"]:
                print("Estoque insuficiente.")
            else:
                break

        except ValueError:
            print("Digite uma quantidade inteira válida.")

    #Atualização do estoque
    livro_localizado["quantidade"] = (livro_localizado["quantidade"] - quantidade_vendida)
     # Cálculo do valor total
    valor_total = livro_localizado["preco"] * quantidade_vendida

    # Aplicação do desconto de 20%
    if livro_localizado["estado"] == "Regular":
        valor_total = valor_total * 0.80

    #Salvamento
    if salvar_livros(acervo):
        print("\n===== RESUMO DA VENDA =====")
        print("Livro:", livro_localizado["titulo"])
        print("Quantidade vendida:", quantidade_vendida)
        print(f"Valor total: R$ {valor_total:.2f}")
        print("Estoque restante:", livro_localizado["quantidade"])
        print("\nVenda registrada com sucesso!")

    else:
        print("Não foi possível registrar a venda")

def excluir_livro():
    """Remove um livro do acervo após localizar pelo código e confirmar a ação.
    Busca o registro pelo código informado, exibe código e título para
    conferência, solicita confirmação explícita (`S` ou `N`) e, se confirmada,
    remove o item da lista e persiste a mudança com `salvar_livros()`.
    """
    acervo = ler_livros()

    if not acervo:
        print("O acervo está vazio.")
        return

    try:
        codigo_livro = int(input("Digite o código do livro: "))

    except ValueError:
        print("Digite um código válido.")
        return

    livro_localizado = None

    for livro in acervo:
        if livro["codigo"] == codigo_livro:
            livro_localizado = livro
            break

    if livro_localizado is None:
        print("Livro não encontrado.")
        return

    print("\n===== LIVRO ENCONTRADO =====")
    print("Código:", livro_localizado["codigo"])
    print("Título:", livro_localizado["titulo"])

    while True:
        confirmacao = input("Tem certeza de que deseja excluir este livro? (S/N): ").strip().upper()
        if confirmacao == "S":
            break

        elif confirmacao == "N":
            print("Exclusão cancelada.")
            return

        else:
            print("Opção inválida. Digite S ou N.")

    acervo.remove(livro_localizado)

    if salvar_livros(acervo):
        print("Livro excluído!")

    else:
        print("Livro não foi excluido.")

def relatorio_estoque():
    """Lista os livros com estoque baixo (quantidade menor ou igual a 2).
    Filtra o acervo carregado por `ler_livros()` e exibe código, título e
    quantidade atual dos exemplares que atingiram o nível crítico de reposição.
    """
    livros = ler_livros()

    livros_baixo = [
        livro for livro in livros
        if livro["quantidade"] <= 2
    ]

    if not livros_baixo:
        print("Não existem livros no estoque.")
        return

    print("\n===== RELATÓRIO DE ESTOQUE =====")

    for livro in livros_baixo:
        print("Código:", livro["codigo"])
        print("Título:", livro["titulo"])
        print("Quantidade:", livro["quantidade"])
        print("-" * 35)

def relatorio_genero():
    """Exibe a contagem de títulos cadastrados agrupados por gênero literário.
    Inicializa um contador zerado para cada gênero definido em `GENEROS`,
    percorre todos os livros do acervo incrementando o respectivo gênero
    e imprime o total de títulos por categoria.
    """
    livros = ler_livros()

    if not livros:
        print("O acervo está vazio.")
        return

    #cria dicionario com os generos literários
    contagem_generos = {
        genero: 0 for genero in GENEROS
    }
    #contar os titulos de cada genero
    for livro in livros:
        genero = livro["genero"]
        contagem_generos[genero] += 1

    print("\n===== RELATÓRIO POR GÊNERO =====")

    for genero, quantidade in contagem_generos.items():
        print(f"{genero}: {quantidade} títulos")

def relatorio_total():
    """Calcula e exibe o valor monetário total de todo o acervo em estoque.
    Multiplica o preço unitário pela quantidade disponível de cada livro
    cadastrado e imprime o somatório formatado em reais (R$).
    """
    livros = ler_livros()

    valor_total = 0

    for livro in livros:
        valor_total += livro["preco"] * livro["quantidade"]

    print("\n===== VALOR TOTAL DO ACERVO =====")
    print(f"Valor total: R$ {valor_total:.2f}")