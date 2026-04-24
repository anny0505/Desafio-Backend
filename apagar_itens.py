from criar_bd import conexao, cursor

def apagar_itens():
    id_item = int(input('Informe o id do item a ser excluído: '))
    comando_avaliar = 'SELECT * FROM itens WHERE id = %s'
    avaliar = (id_item,)
    cursor.execute(comando_avaliar, avaliar)
    resposta = cursor.fetchall()

    if not resposta:
        print('Id não existe')
        return

    apagar_itens_sql = '''DELETE FROM itens WHERE id = %s'''
    id_item = (id_item,)

    cursor.execute(apagar_itens_sql, id_item)
    conexao.commit()

    print('Item apagado com sucesso')
