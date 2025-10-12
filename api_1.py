from flask import Flask, request, jsonify
app = Flask (__name__)
@app.route("/API/info")
def home():
    return {"course": "topic"}
Books = [{"id": 1, "tittle" : "A guide to coding"},{"id":2, "tittle": "Coding for beginners"}]

# Get API
@app.route("/Books",methods = ["GET"])
def books():
    return jsonify(Books)

@app.route("/Books/<int:book_id>", methods = ["GET"])
def get_books(book_id):
    for i in Books:
        if i["id"] == book_id:
            return jsonify(i)
    return jsonify({"error": "book not found"}),404

@app.route("/Books", methods = ["POST"])
def add_books():
    #saving info from the user
    new_book = request.get_json()
    Books.append(new_book)
    return jsonify(new_book),201

#Hello
@app.route("/Books/<int:book_id>", methods=["PUT"])
def update_book(book_id):
    updated_book = request.get_json()
    for book in Books:
        if book["id"] == book_id:
            book.update(updated_book)
            return jsonify(book)
    return jsonify({"error": "Book not found"}), 404

@app.route("/Books/<int:book_id>", methods=["DELETE"])
def delete_book(book_id):
    for i in Books:
        if i["id"] == book_id:
            Books.remove(i)
            return jsonify({"message": "book deleted successfully"})
    return jsonify({"error": "book not found"}), 404


if __name__ == "__main__":
    # debug=True = auto-reload on code changes, show errors
    app.run(debug=True)