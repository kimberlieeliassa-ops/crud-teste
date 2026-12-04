# Arquivo principal do projeto: servidor Flask que atende o index.html e o script.js
from flask import Flask, request, jsonify
# Permite a comunicação entre o front-end e a API
from flask_cors import CORS
# Importa a função de conexão com o banco de dados
from conexao import conectar
# Cria a aplicação Flask
app = Flask(__name__)
# Habilita o CORS na aplicação
CORS(app)

# [R] READ - Listar todos os itens cadastrados
@app.route("/itens", methods=["GET"])
def listar_itens():
    conn = conectar()
    cursor = conn.cursor(dictionary=True)
    # Busca os itens no banco, exibindo os mais recentes primeiro
    cursor.execute("SELECT * FROM itens ORDER BY id DESC")
    lista = cursor.fetchall()

    cursor.close()
    conn.close()

    # Converte a data para o formato dia/mês/ano
    for item in lista:
        if item["data_encontro"]:
            item["data_encontro"] = item["data_encontro"].strftime("%d/%m/%Y")

    # Retorna todos os itens encontrados
    return jsonify(lista), 200

# [C] CREATE - Cadastrar um novo item perdido
@app.route("/itens", methods=["POST"])
def criar_item():
    dados = request.get_json()

    # Verifica se o título e o local foram preenchidos
    if not dados.get("titulo") or not dados.get("local_encontrado"):
        return jsonify({"erro": "Título e local são obrigatórios!"}), 400

    conn = conectar()
    cursor = conn.cursor()
    
    # Prepara o comando para inserir o novo item no banco de dados
    sql = """
        INSERT INTO itens (titulo, descricao, local_encontrado, data_encontro)
        VALUES (%s, %s, %s, %s)
    """
    valores = (
        dados["titulo"],
        dados.get("descricao", ""),
        dados["local_encontrado"],
        dados["data_encontro"]
    )

    cursor.execute(sql, valores)
    conn.commit() # Confirma a gravação no banco

    novo_id = cursor.lastrowid
    cursor.close()
    conn.close()
    # Retorna a confirmação do cadastro
    return jsonify({"mensagem": "Item cadastrado!", "id": novo_id}), 201

# [U] UPDATE - Registrar a devolução de um item pelo ID
@app.route("/itens/<int:id>/devolver", methods=["PUT"])
def devolver_item(id):
    dados = request.get_json()
    retirado_por = dados.get("retirado_por")
    # Verifica se o nome de quem retirou foi informado
    if not retirado_por:
        return jsonify({"erro": "Informe o nome de quem retirou o item."}), 400

    conn = conectar()   
    cursor = conn.cursor()
    # Atualiza o status para "Devolvido" e registra quem retirou
    sql = """
        UPDATE itens
        SET status = 'Devolvido', retirado_por = %s
        WHERE id = %s
    """
    cursor.execute(sql, (retirado_por, id))
    conn.commit()

    linhas_afetadas = cursor.rowcount
    cursor.close()
    conn.close()

    # Informa se o item não foi encontrado ou se a devolução foi registrada
    if linhas_afetadas == 0:
        return jsonify({"erro": "Item não encontrado."}), 404
    return jsonify({"mensagem": "Devolução registrada com sucesso!"}), 200

# [D] DELETE - Excluir um registro pelo ID
# Remove um item cadastrado incorretamente ou que não é mais necessário
@app.route("/itens/<int:id>", methods=["DELETE"])
def deletar_item(id):
    conn = conectar()
    cursor = conn.cursor()
    # Exclui o item correspondente ao ID informado
    sql = "DELETE FROM itens WHERE id = %s"
    cursor.execute(sql, (id,)) # Atenção à vírgula na tupla de 1 elemento: (id,)
    conn.commit()

    linhas_afetadas = cursor.rowcount
    cursor.close()
    conn.close()

    # Informa se o item não foi encontrado
    if linhas_afetadas == 0:
        return jsonify({"erro": "Item não encontrado."}), 404

    # Confirma que o item foi removido do sistema
    return jsonify({"mensagem": "Item removido do sistema."}), 200
    
# Inicia o servidor
if __name__ == "__main__":
    app.run(debug=True, port=5000)