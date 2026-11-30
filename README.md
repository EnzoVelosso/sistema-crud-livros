# Sebo Encontro dos Rios

Sistema de gerenciamento de acervo para o **Sebo Encontro dos Rios**, desenvolvido em Python como trabalho final da disciplina **Programação I – Python**, do curso de Engenharia de Software do Centro Universitário Santo Agostinho (UNIFSA).

## Sobre o projeto

O projeto propõe substituir o controle manual do estoque de livros, feito em caderno, por um sistema executado no terminal. A aplicação organiza as informações dos livros, permite consultar e atualizar o acervo e registra as alterações em arquivo para que os dados permaneçam salvos quando o programa for encerrado.

Cada livro possui os seguintes dados:

Código: identificador gerado pelo sistema;
Título e autor;
ISBN;
Gênero: Romance, Ficção, Cordel, Poesia, Didático, Infantil, Biografia ou Outros;
Estado de conservação: Ótimo, Bom ou Regular;
Preço;
Quantidade em estoque.

## Funcionalidades

O sistema contempla as operações e consultas previstas para o trabalho:

- **Cadastrar livros:** inserir um novo livro, com código gerado automaticamente e validação dos dados;
- **Listar acervo:** visualizar os livros cadastrados e suas principais informações;
- **Buscar livros:** localizar registros pelo código ou por parte do título;
- **Editar livros:** alterar um ou mais dados de um livro cadastrado;
- **Registrar venda:** informar a quantidade vendida, calcular o valor da venda e atualizar o estoque. Livros em estado *Regular* recebem 20% de desconto;
- **Excluir livros:** remover um registro mediante confirmação;
- **Consultar relatórios:** visualizar livros com estoque baixo (duas unidades ou menos), quantidade de títulos por gênero e valor total do acervo;
- **Salvar dados:** preservar as alterações em arquivo para recuperá-las na próxima execução.

## Como executar

### Pré-requisitos

- Python 3 instalado;
- Git instalado (opcional, para clonar o repositório).

### Passos

1. Clone o repositório:

   ```bash
   git clone <URL_DO_REPOSITORIO>
   ```

2. Entre na pasta do projeto:

   ```bash
   cd sebo-encontro-dos-rios
   ```

3. Execute o programa:

   ```bash
   python main.py
   ```

   Em alguns ambientes, pode ser necessário utilizar `python3 main.py`.

## Armazenamento dos dados

Os registros do acervo são carregados de um arquivo de dados no início da execução. Quando o usuário cadastra, edita, vende ou exclui um livro, as alterações devem ser gravadas nesse arquivo. Assim, os dados podem ser recuperados quando o programa for iniciado novamente.

Na estrutura apresentada neste README, o arquivo de exemplo é `dados/acervo.json`. A extensão e o caminho devem corresponder ao formato escolhido no código.

## Integrantes

- **Integrante 1:** Enzo Veloso
                    https://github.com/EnzoVelosso
- **Integrante 2:** José Teixeira
                    https://github.com/Dev-JoseTeixeira
Projeto acadêmico desenvolvido em dupla.
