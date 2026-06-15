from flask import Flask, request, jsonify, send_from_directory
import pymysql
import logging

app = Flask(__name__)

# Включаем логирование, чтобы видеть все запросы в консоли
logging.basicConfig(level=logging.INFO)

# НАСТРОЙКА MYSQL: Обязательно впиши свой пароль вместо ТВОЙ_ПАРОЛЬ
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'greg1234',
    'database': 'devops_db',
    'cursorclass': pymysql.cursors.DictCursor
}

def get_db_connection():
    return pymysql.connect(**DB_CONFIG)

# Главная страница: отдаем файл index.html из корня проекта
@app.route('/')
def index():
    app.logger.info("DevOps Log: Запрос главной страницы. Отдаем index.html")
    return send_from_directory('.', 'index.html')

# API: Получить все заметки из базы данных
@app.route('/api/notes', methods=['GET'])
def get_notes():
    app.logger.info("DevOps Log: GET запрос. Забираем данные из MySQL")
    connection = get_db_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM notes ORDER BY id DESC")
            return jsonify(cursor.fetchall()), 200
    finally:
        connection.close()

# API: Создать новую заметку в базе данных
@app.route('/api/notes', methods=['POST'])
def create_note():
    data = request.get_json()
    title = data.get('title')
    content = data.get('content')
    app.logger.info(f"DevOps Log: POST запрос. Пишем в MySQL заметку: {title}")
    
    connection = get_db_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute("INSERT INTO notes (title, content) VALUES (%s, %s)", (title, content))
        connection.commit()
        return jsonify({"status": "success"}), 201
    finally:
        connection.close()

if __name__ == '__main__':
    # Запускаем на порту 5001 для внешней сети
    app.run(host='0.0.0.0', port=5001, debug=True)
