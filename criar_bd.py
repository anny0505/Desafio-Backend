# Sistema de Gerenciamento de produtos em estoque de uma loja de eletrônicos
import mysql.connector
#criando conexão entre o Pycharm e Xampp
conexao = mysql.connector.connect(
    host = 'localhost',
    user = 'root',
    password = '',
)
#cursor --> Responsável por levar os comandos SQL para o XAMPP
cursor = conexao.cursor()

#criar banco de dados
cursor.execute('CREATE DATABASE IF NOT EXISTS produtos')

#selecionar banco de dados para realizar manipulações
cursor.execute('USE produtos')

criar_bd = '''CREATE TABLE IF NOT EXISTS itens(
id INT AUTO_INCREMENT PRIMARY KEY,
nome VARCHAR(100) NOT NULL,
preco DECIMAL(10,2) NOT NULL,
quantidade INT DEFAULT 1
)'''

cursor.execute(criar_bd)

print('Tabela itens criada com sucesso')


