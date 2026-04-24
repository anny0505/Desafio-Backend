from adicionar_itens import adicionar_itens
from buscar_itens import buscar_itens
from atualizar_itens import atualizar_itens
from apagar_itens import apagar_itens
from criar_bd import conexao
from criar_bd import cursor

while True:
    print('''
    1 - Adicionar Item
    2 - Buscar Itens
    3 - Modificar itens
    4 - Apagar itens
    0 - Sair do Programa
    ''')
    opcao = int(input('Digite a opção selecionada: '))
    while opcao < 0 or opcao > 4:
        opcao = int(input('Digite a opção selecionada: '))

    if opcao == 1:
        adicionar_itens()
    elif opcao == 2:
        buscar_itens()
    elif opcao == 3:
        atualizar_itens()
    elif opcao == 4:
        apagar_itens()
    else:
        print('Saindo do programa...')
        break

cursor.close()
conexao.close()

