# Conecta o sistema ao banco de dados MySQL
import mysql.connector

# Cria a conexão com o banco de dados
# Permite que o sistema acesse as informações salvas no MySQL
def conectar():
    return mysql.connector.connect(
        host="localhost",       # Endereço do servidor MySQL
        user="root",            # Usuário do banco de dados
        password="root@root",   # Senha do MySQL (altere se necessário)
        database="achados_perdidos"  # Nome do banco criado no Módulo 2
    )