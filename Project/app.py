from flask import Flask, request, Response
import json

# Создаем Flask приложение
app = Flask(__name__)
# Отключаем преобразование Unicode в ASCII для корректного отображения русских букв
app.json.ensure_ascii = False

# Наша "база данных" - список книг (каждая книга - словарь)
books = [
    {"id": 1, "title": "Python для начинающих", "author": "Иван Иванов"},
    {"id": 2, "title": "Flask руководство", "author": "Петр Петров"}
]

# Функция для формирования JSON-ответа
def json_response(data, status=200):
    """Возвращает JSON-ответ с правильной кодировкой"""
    return Response(
        json.dumps(data, ensure_ascii=False, indent=2),
        status=status,
        mimetype='application/json; charset=utf-8'
    )

# Маршрут для главной страницы
@app.route('/')
def home():
    """Главная страница с описанием API"""
    return json_response({
        "message": "Добро пожаловать в книжный API!",
        "endpoints": {
            "get_books": {"method": "GET", "url": "/books", "description": "Получить все книги"},
            "get_book": {"method": "GET", "url": "/books/<id>", "description": "Получить книгу по ID"},
            "add_book": {"method": "POST", "url": "/books", "description": "Добавить новую книгу"},
            "update_book": {"method": "PUT", "url": "/books/<id>", "description": "Обновить книгу"},
            "delete_book": {"method": "DELETE", "url": "/books/<id>", "description": "Удалить книгу"}
        }
    })

# Обработчик для favicon.ico (чтобы не было 404 ошибки в логах)
@app.route('/favicon.ico')
def favicon():
    return Response(status=204)

# 1. Получить все книги (GET)
@app.route('/books', methods=['GET'])
def get_books():
    """Возвращает список всех книг"""
    return json_response({
        "count": len(books),
        "books": books
    })

# 2. Получить книгу по ID (GET с параметром)
@app.route('/books/<int:book_id>', methods=['GET'])
def get_book(book_id):
    """Возвращает книгу по указанному ID"""
    book = next((book for book in books if book["id"] == book_id), None)
    if book:
        return json_response(book)
    return json_response({"error": "Книга с таким ID не найдена"}, 404)

# 3. Добавить новую книгу (POST)
@app.route('/books', methods=['POST'])
def add_book():
    """Добавляет новую книгу в коллекцию"""
    try:
        new_book = request.get_json()
        
        # Проверяем обязательные поля
        if not new_book:
            return json_response({"error": "Необходимо передать данные книги"}, 400)
        if 'title' not in new_book or not new_book['title']:
            return json_response({"error": "Не указано название книги"}, 400)
        if 'author' not in new_book or not new_book['author']:
            return json_response({"error": "Не указан автор книги"}, 400)
        
        # Генерируем новый ID
        new_id = max(book["id"] for book in books) + 1 if books else 1
        new_book["id"] = new_id
        books.append(new_book)
        
        return json_response({
            "message": "Книга успешно добавлена",
            "book": new_book
        }, 201)
    except Exception as e:
        return json_response({"error": f"Ошибка сервера: {str(e)}"}, 500)

# 4. Обновить книгу (PUT с параметром)
@app.route('/books/<int:book_id>', methods=['PUT'])
def update_book(book_id):
    """Обновляет данные книги по указанному ID"""
    try:
        book_data = request.get_json()
        book = next((book for book in books if book["id"] == book_id), None)
        
        if not book:
            return json_response({"error": "Книга с таким ID не найдена"}, 404)
        if not book_data:
            return json_response({"error": "Необходимо передать новые данные книги"}, 400)
        
        # Обновляем только переданные поля
        for key in ['title', 'author']:
            if key in book_data:
                book[key] = book_data[key]
                
        return json_response({
            "message": "Книга успешно обновлена",
            "book": book
        })
    except Exception as e:
        return json_response({"error": f"Ошибка сервера: {str(e)}"}, 500)

# 5. Удалить книгу (DELETE с параметром)
@app.route('/books/<int:book_id>', methods=['DELETE'])
def delete_book(book_id):
    """Удаляет книгу по указанному ID"""
    global books
    book = next((book for book in books if book["id"] == book_id), None)
    
    if not book:
        return json_response({"error": "Книга с таким ID не найдена"}, 404)
    
    books = [book for book in books if book["id"] != book_id]
    return json_response({
        "message": "Книга успешно удалена",
        "book_id": book_id
    })

# Обработчик для несуществующих маршрутов
@app.errorhandler(404)
def not_found(e):
    return json_response({
        "error": "Маршрут не найден",
        "available_routes": {
            "home": "/",
            "books": "/books"
        }
    }, 404)

if __name__ == '__main__':
    # Запускаем сервер на всех интерфейсах (0.0.0.0) порт 5000
    app.run(host='0.0.0.0', port=5000, debug=True)