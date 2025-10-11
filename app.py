from flask import Flask, render_template, request, redirect, url_for, flash
from library import library
from models import Book, Member

app = Flask(__name__)
app.secret_key = "dev-key"

lib = Library()

def seed_if_empty():
    if not lib.books and not lib.members:
        lib.add_book("Bajo la misma estrella", "Andres Manuel Lopez Obrador", 2010)
        lib.add_book("Mein kampf", "Adolfo Hittler", 1940)
        lib.add_book("Meridiano de sange", "Cormac Mccarthy", 1960)
        lib.add_book("Cañitas", "Carlos Trejo", 1960)

        lib.add_member("Ana Sofia")
        lib.add_member("Juan Gabriel")
        