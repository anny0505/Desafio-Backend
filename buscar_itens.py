from criar_bd import cursor

def buscar_itens():
    print('-*-' * 5, 'Buscar Item', '-*-' * 5)
    buscar_itens_sql = '''SELECT * FROM itens'''

    cursor.execute(buscar_itens_sql)
    lista_produtos = cursor.fetchall()

    for item in lista_produtos:
        print(f'ID do Produto: {item[0]} | Produto: {item[1]} | Preço: {item[2]} | Quantidade: {item[3]}')
