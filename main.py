from estoque_dao import EstoqueDao
# -------- MENU --------

def main():
    dao = EstoqueDao()
    def menu():
        while True:

            print("\n==== SISTEMA DE ESTOQUE ====")
            print("1 - Inserir categoria")
            print("2 - Inserir produto")
            print("3 - Listar produtos")
            print("4 - Atualizar produto")
            print("5 - Deletar produto")
            print("6 - Entrada no estoque")
            print("7 - Saída no estoque")
            print("8 - Relatório")
            print("0 - Sair")

            op = input("Escolha: ")

            if op == "1":
                nome = input("Nome categoria: ")
                dao.inserir_categoria(nome)

            elif op == "2":
                nome = input("Nome produto: ")
                qtd = int(input("Quantidade: "))
                preco = float(input("Preço: "))
                cat = int(input("ID categoria: "))
                dao.inserir_produto(nome, qtd, preco, cat)

            elif op == "3":
                dao.listar_produtos()

            elif op == "4":
                id = int(input("ID: "))
                nome = input("Nome: ")
                qtd = int(input("Quantidade: "))
                preco = float(input("Preço: "))
                dao.atualizar_produto(id, nome, qtd, preco)

            elif op == "5":
                id = int(input("ID: "))
                dao.deletar_produto(id)

            elif op == "6":
                id = int(input("ID produto: "))
                qtd = int(input("Quantidade: "))
                dao.entrada_produto(id, qtd)

            elif op == "7":
                id = int(input("ID produto: "))
                qtd = int(input("Quantidade: "))
                dao.saida_produto(id, qtd)

            elif op == "8":
                dao.relatorio_estoque()

            elif op == "0":
                break

            else:
                print("Opção inválida")

    # -------- EXECUTAR --------

    menu()
if __name__ == "__main__":
    main()