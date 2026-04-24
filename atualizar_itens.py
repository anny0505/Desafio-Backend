from criar_bd import conexao, cursor

def atualizar_itens():
    print('-*-' * 5, 'Atualizar Item', '-*-' * 5)
    print('Menu de Opções')
    print(
    '''
    1: Mudar nome
    2: Mudar preço
    3: Mudar quantidade
    ''')

    opcao = int(input('Digite a opção escolhida: '))

    while opcao < 1 or opcao > 3:
        print('Menu de Opções')
        print(
            '''
            1: Mudar nome
            2: Mudar preço
            3: Mudar quantidade
            ''')
        opcao = int(input('Erro! Digite opção correta: '))

    id_item = int(input('Digite o id do produto a atualizar: '))

    # estrutura pra avaliar se um determinado id existe pra fazer modificação
    comando_avaliar = 'SELECT * FROM itens WHERE id = %s'
    avaliar = (id_item,)
    cursor.execute(comando_avaliar, avaliar)
    resposta = cursor.fetchall()

    if not resposta:
        print('Id não existe')
        return

    if opcao == 1:
        nome = input('Digite um novo nome: ').lower()
        while nome == '':
            print('ERRO! O NOME É OBRIGATÓRIO!')
            nome = input('Digite o nome do produto: ')

        comando_sql = '''UPDATE itens
        SET nome = %s WHERE id = %s'''
        valores = (nome, id_item)
        cursor.execute(comando_sql, valores)
        conexao.commit()

    elif opcao == 2:
        preco = float(input('Digite o novo preço: '))
        while preco <= 0:
            print('ERRO! INSIRA UM PREÇO VÁLIDO!')
            preco = float(input('Insira o preço do produto: '))

        comando_sql = '''UPDATE itens
                SET preco = %s WHERE id = %s'''
        valores = (preco, id_item)
        cursor.execute(comando_sql, valores)
        conexao.commit()

    else:
        quantidade = int(input('Digite a quantidade de itens atual: '))
        while quantidade < 0:
            print('ERRO! INSIRA UMA QUANTIDADE VÁLIDA DE ITENS')
            quantidade = int(input('Insira a quantidade de itens disponível: '))

        comando_sql = '''UPDATE itens
                SET quantidade = %s WHERE id = %s'''
        valores = (quantidade, id_item)
        cursor.execute(comando_sql, valores)
        conexao.commit()


    print('Finalizado!')


