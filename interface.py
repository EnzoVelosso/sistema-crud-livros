
import tkinter as tk
from tkinter import ttk, messagebox
import math

from arquivos import ler_livros, salvar_livros
from dados import GENEROS, ESTADOS

def iniciar_interface():

    janela = tk.Tk()
    janela.title("Sebo Encontro dos Rios")
    janela.geometry("1000x650")
    janela.minsize(850, 550)

    estilo = ttk.Style()
    estilo.configure("Treeview", rowheight=30)
    estilo.configure(
        "Treeview.Heading",
        font=("Arial", 10, "bold")
    )

    cabecalho = ttk.Frame(janela, padding=20)
    cabecalho.pack(fill="x")

    ttk.Label(
        cabecalho,
        text="SEBO ENCONTRO DOS RIOS",
        font=("Arial", 20, "bold")
    ).pack(anchor="w")

    ttk.Label(
        cabecalho,
        text="Sistema de gerenciamento de livros"
    ).pack(anchor="w")

    conteudo = ttk.Frame(janela, padding=20)
    conteudo.pack(fill="both", expand=True)

    ttk.Label(
        conteudo,
        text="Acervo de livros",
        font=("Arial", 15, "bold")
    ).pack(anchor="w", pady=(0, 15))

    colunas = (
        "codigo",
        "titulo",
        "autor",
        "genero",
        "preco",
        "quantidade"
    )

    tabela = ttk.Treeview(
        conteudo,
        columns=colunas,
        show="headings"
    )

    titulos = {
        "codigo": "Código",
        "titulo": "Título",
        "autor": "Autor",
        "genero": "Gênero",
        "preco": "Preço (R$)",
        "quantidade": "Quantidade"
    }

    larguras = {
        "codigo": 65,
        "titulo": 220,
        "autor": 180,
        "genero": 120,
        "preco": 100,
        "quantidade": 100
    }

    for coluna in colunas:
        tabela.heading(coluna, text=titulos[coluna])
        tabela.column(
            coluna,
            width=larguras[coluna],
            anchor="center"
        )

    area_tabela = ttk.Frame(conteudo)
    area_tabela.pack(fill="both", expand=True)

    rolagem = ttk.Scrollbar(
        area_tabela,
        orient="vertical",
        command=tabela.yview
    )

    tabela.configure(yscrollcommand=rolagem.set)

    tabela.pack(side="left", fill="both", expand=True)
    rolagem.pack(side="right", fill="y")

    def atualizar_tabela():

        for item in tabela.get_children():
            tabela.delete(item)

        livros = ler_livros()

        for livro in livros:
            tabela.insert(
                "",
                "end",
                values=(
                    livro["codigo"],
                    livro["titulo"],
                    livro["autor"],
                    livro["genero"],
                    f"{livro['preco']:.2f}".replace(".", ","),
                    livro["quantidade"]
                )
            )

    def abrir_cadastro():

        formulario = tk.Toplevel(janela)
        formulario.title("Cadastrar livro")
        formulario.geometry("450x520")
        formulario.resizable(False, False)

        formulario.transient(janela)
        formulario.grab_set()

        ttk.Label(
            formulario,
            text="CADASTRAR NOVO LIVRO",
            font=("Arial", 16, "bold")
        ).pack(pady=20)

        campos = ttk.Frame(formulario, padding=20)
        campos.pack(fill="both", expand=True)

        ttk.Label(campos, text="Título:").grid(
            row=0, column=0, sticky="w", pady=6
        )

        campo_titulo = ttk.Entry(campos, width=40)
        campo_titulo.grid(row=0, column=1, pady=6)

        ttk.Label(campos, text="Autor:").grid(
            row=1, column=0, sticky="w", pady=6
        )

        campo_autor = ttk.Entry(campos, width=40)
        campo_autor.grid(row=1, column=1, pady=6)

        ttk.Label(campos, text="ISBN:").grid(
            row=2, column=0, sticky="w", pady=6
        )

        campo_isbn = ttk.Entry(campos, width=40)
        campo_isbn.grid(row=2, column=1, pady=6)

        ttk.Label(campos, text="Gênero:").grid(
            row=3, column=0, sticky="w", pady=6
        )

        campo_genero = ttk.Combobox(
            campos,
            values=GENEROS,
            state="readonly",
            width=37
        )

        campo_genero.grid(row=3, column=1, pady=6)
        campo_genero.current(0)

        ttk.Label(campos, text="Estado:").grid(
            row=4, column=0, sticky="w", pady=6
        )

        campo_estado = ttk.Combobox(
            campos,
            values=ESTADOS,
            state="readonly",
            width=37
        )

        campo_estado.grid(row=4, column=1, pady=6)
        campo_estado.current(0)

        ttk.Label(campos, text="Preço (R$):").grid(
            row=5, column=0, sticky="w", pady=6
        )

        campo_preco = ttk.Entry(campos, width=40)
        campo_preco.grid(row=5, column=1, pady=6)

        ttk.Label(campos, text="Quantidade:").grid(
            row=6, column=0, sticky="w", pady=6
        )

        campo_quantidade = ttk.Entry(campos, width=40)
        campo_quantidade.grid(row=6, column=1, pady=6)

        def salvar_cadastro():

            titulo = campo_titulo.get().strip()
            autor = campo_autor.get().strip()
            isbn = campo_isbn.get().strip()
            genero = campo_genero.get()
            estado = campo_estado.get()

            if not titulo or not autor:
                messagebox.showwarning(
                    "Atenção",
                    "Título e autor não podem ficar vazios."
                )
                return

            if len(isbn) != 13 or not isbn.isdigit():
                messagebox.showwarning(
                    "ISBN inválido",
                    "O ISBN deve possuir exatamente 13 números."
                )
                return

            livros = ler_livros()

            isbns_existentes = {
                livro["isbn"] for livro in livros
            }

            if isbn in isbns_existentes:
                messagebox.showwarning(
                    "ISBN duplicado",
                    "Esse ISBN já está cadastrado."
                )
                return

            try:
                preco = float(
                    campo_preco.get().strip().replace(",", ".")
                )

                if not math.isfinite(preco) or preco <= 0:
                    messagebox.showwarning(
                        "Preço inválido",
                        "O preço deve ser maior que zero."
                    )
                    return

            except ValueError:
                messagebox.showwarning(
                    "Preço inválido",
                    "Digite um preço numérico válido."
                )
                return

            try:
                quantidade = int(campo_quantidade.get())

                if quantidade < 0:
                    messagebox.showwarning(
                        "Quantidade inválida",
                        "A quantidade não pode ser negativa."
                    )
                    return

            except ValueError:
                messagebox.showwarning(
                    "Quantidade inválida",
                    "Digite uma quantidade inteira válida."
                )
                return

            codigo = 1

            for livro in livros:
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

            livros.append(novo_livro)

            if salvar_livros(livros):
                messagebox.showinfo(
                    "Sucesso",
                    "Livro cadastrado com sucesso!"
                )

                formulario.destroy()
                atualizar_tabela()

            else:
                messagebox.showerror(
                    "Erro",
                    "Não foi possível salvar o livro."
                )

        botoes_formulario = ttk.Frame(
            formulario,
            padding=10
        )
        botoes_formulario.pack()

        ttk.Button(
            botoes_formulario,
            text="Cadastrar livro",
            command=salvar_cadastro
        ).pack(side="left", padx=5)

        ttk.Button(
            botoes_formulario,
            text="Cancelar",
            command=formulario.destroy
        ).pack(side="left", padx=5)

    botoes = ttk.Frame(janela, padding=20)
    botoes.pack(fill="x")

    ttk.Button(
        botoes,
        text="Cadastrar livro",
        command=abrir_cadastro
    ).pack(side="left", padx=5)

    ttk.Button(
        botoes,
        text="Atualizar acervo",
        command=atualizar_tabela
    ).pack(side="left", padx=5)

    ttk.Button(
        botoes,
        text="Sair",
        command=janela.destroy
    ).pack(side="right")

    atualizar_tabela()

    janela.mainloop()


if __name__ == "__main__":
    iniciar_interface()
