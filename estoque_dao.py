from conexao import conectar
# -------- CATEGORIAS --------
class EstoqueDao:

    def inserir_categoria(self, nome):
        conn = conectar()
        cur = conn.cursor()

        cur.execute(
            "INSERT INTO categorias (nome) VALUES (%s)",
            (nome,)
        )

        conn.commit()
        cur.close()
        conn.close()

    # -------- PRODUTOS --------

    def inserir_produto(self, nome, quantidade, preco, categoria_id):
        conn = conectar()
        cur = conn.cursor()

        cur.execute(
            """INSERT INTO produtos
            (nome, quantidade, preco, categoria_id)
            VALUES (%s, %s, %s, %s)""",
            (nome, quantidade, preco, categoria_id)
        )

        conn.commit()
        cur.close()
        conn.close()

    def listar_produtos(self):
        conn = conectar()
        cur = conn.cursor()

        cur.execute("""
            SELECT p.id, p.nome, p.quantidade, p.preco, c.nome
            FROM produtos p
            JOIN categorias c ON p.categoria_id = c.id
            ORDER BY p.id
        """)

        dados = cur.fetchall()

        print("\n--- PRODUTOS ---")
        for d in dados:
            print(f"ID: {d[0]} | Nome: {d[1]} | Qtd: {d[2]} | Preço: {d[3]} | Categoria: {d[4]}")

        cur.close()
        conn.close()

    def atualizar_produto(self, id, nome, quantidade, preco):
        conn = conectar()
        cur = conn.cursor()

        cur.execute("""
            UPDATE produtos
            SET nome=%s, quantidade=%s, preco=%s
            WHERE id=%s
        """, (nome, quantidade, preco, id))

        conn.commit()
        cur.close()
        conn.close()

    def deletar_produto(self, id):
        conn = conectar()
        cur = conn.cursor()

        cur.execute(
            "DELETE FROM produtos WHERE id=%s",
            (id,)
        )

        conn.commit()
        cur.close()
        conn.close()

    # -------- MOVIMENTAÇÃO --------

    def entrada_produto(self, produto_id, quantidade):
        conn = conectar()
        cur = conn.cursor()

        cur.execute("""
            UPDATE produtos
            SET quantidade = quantidade + %s
            WHERE id = %s
        """, (quantidade, produto_id))

        cur.execute("""
            INSERT INTO movimentacoes (produto_id, tipo, quantidade)
            VALUES (%s, 'ENTRADA', %s)
        """, (produto_id, quantidade))

        conn.commit()
        cur.close()
        conn.close()

    def saida_produto(self, produto_id, quantidade):
        conn = conectar()
        cur = conn.cursor()

        cur.execute("""
            UPDATE produtos
            SET quantidade = quantidade - %s
            WHERE id = %s
        """, (quantidade, produto_id))

        cur.execute("""
            INSERT INTO movimentacoes (produto_id, tipo, quantidade)
            VALUES (%s, 'SAIDA', %s)
        """, (produto_id, quantidade))

        conn.commit()
        cur.close()
        conn.close()

    # -------- RELATÓRIO (GROUP BY) --------

    def relatorio_estoque(self):
        conn = conectar()
        cur = conn.cursor()

        cur.execute("""
            SELECT c.nome, SUM(p.quantidade)
            FROM produtos p
            JOIN categorias c ON p.categoria_id = c.id
            GROUP BY c.nome
        """)

        dados = cur.fetchall()

        print("\n--- ESTOQUE POR CATEGORIA ---")
        for d in dados:
            print(f"Categoria: {d[0]} | Total: {d[1]}")

        cur.close()
        conn.close()