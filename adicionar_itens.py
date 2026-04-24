from criar_bd import conexao, cursor

def adicionar_itens():
    print('-*-' * 5, 'Adicionar Item', '-*-' * 5)

    nome = input('Informe o nome do produto: ').lower()
    while nome == '':
        print('ERRO! O NOME É OBRIGATÓRIO!')
        nome = input('Digite o nome do produto: ')

    preco = float(input('Informe o preço do produto: '))
    while preco <= 0:
        print('ERRO! INSIRA UM PREÇO VÁLIDO!')
        preco = float(input('Insira o preço do produto: '))

    quantidade = int(input('Informe a quantidade disponível do produto: '))
    while quantidade < 0:
        print('ERRO! INSIRA UMA QUANTIDADE VÁLIDA DE ITENS')
        quantidade = int(input('Insira a quantidade de itens disponível: '))

    comando_adicionar = '''INSERT INTO itens (nome, preco, quantidade)
    VALUES (%s, %s, %s)
    '''
    valores = (nome, preco, quantidade)

    cursor.execute(comando_adicionar, valores)

    conexao.commit()

    print(f'O item {nome} foi cadastrado com sucesso!')
