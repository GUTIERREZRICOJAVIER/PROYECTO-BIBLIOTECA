from flask import Flask, render_template, request, redirect, url_for, flash
from library import Library

app = Flask(__name__)
app.secret_key = "dev-key"

lib = Library()

# Semilla inicial
def seed_if_empty():
    if not lib.books and not lib.members:
        lib.add_book("El Principito", "Antoine de Saint-Exupéry", 1943)
        lib.add_book("Cien Años de Soledad", "Gabriel García Márquez", 1967)
        lib.add_member("Javier")
        lib.add_member("Valentina")

seed_if_empty()

# Página de inicio
@app.route("/")
def index():
    totals = {
        "books": len(lib.books),
        "members": len(lib.members),
        "available": sum(1 for b in lib.books if b.available)
    }
    return render_template("index.html", totals=totals)

# Página de libros
@app.route("/books", methods=["GET", "POST"])
def books():
    q = request.args.get("q", "")
    if request.method == "POST":
        title = request.form["title"]
        author = request.form["author"]
        year = int(request.form["year"])
        lib.add_book(title, author, year)
        flash("Libro agregado correctamente", "success")
        return redirect(url_for("books"))

    books_list = lib.search_books(q) if q else lib.books
    return render_template("books.html", books=books_list, q=q)

# Página de miembros
@app.route("/members", methods=["GET", "POST"])
def members():
    if request.method == "POST":
        name = request.form["name"]
        lib.add_member(name)
        flash("Miembro agregado correctamente", "success")
        return redirect(url_for("members"))
    return render_template("members.html", members=lib.members)

if __name__ == "__main__":
    app.run(debug=True)
