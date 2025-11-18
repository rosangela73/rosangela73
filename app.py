from flask import Flask, jsonify, request, render_template
import mysql.connector

app = Flask(__name__)

# Conectar ao banco de dados MySQL
def conectar_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",  # Usuário padrão do XAMPP
        password="",  # Sem senha para o usuário root no XAMPP
        database="usuarios_db"  # Nome do banco de dados
    )

# Página inicial
@app.route('/')
def index():
    db = conectar_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM usuarios")
    usuarios = cursor.fetchall()
    cursor.close()
    db.close()
    return render_template('index.html', usuarios=usuarios)

# Rota para cadastrar usuário
@app.route('/cadastrar', methods=['POST'])
def cadastrar_usuario():
    nome = request.form['nome']
    email = request.form['email']
    idade = request.form['idade']

    db = conectar_db()
    cursor = db.cursor()
    cursor.execute("INSERT INTO usuarios (nome, email, idade) VALUES (%s, %s, %s)", (nome, email, idade))
    db.commit()
    cursor.close()
    db.close()

    return render_template('index.html', mensagem="Usuário cadastrado com sucesso!")

if __name__ == '__main__':
    app.run(debug=True)
