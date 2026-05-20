from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///library.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
migrate = Migrate(app, db)

# Таблиця для Many-to-Many
book_category = db.Table('book_category',
    db.Column('book_id', db.Integer, db.ForeignKey('book.id'), primary_key=True),
    db.Column('category_id', db.Integer, db.ForeignKey('category.id'), primary_key=True)
)

class Author(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    books = db.relationship('Book', backref='author', lazy=True)

class Category(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True, nullable=False)

class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    author_id = db.Column(db.Integer, db.ForeignKey('author.id'), nullable=False)
    categories = db.relationship('Category', secondary=book_category, lazy='subquery',
        backref=db.backref('books', lazy=True))

# Завдання 4: Транзакційна атомарність (CRUD)
def safe_create_book():
    try:
        a = Author(name="Іван Франко")
        db.session.add(a)
        db.session.flush() # отримуємо a.id без коміту

        b = Book(title="Захар Беркут", author_id=a.id)
        db.session.add(b)
        
        # Імітація помилки для перевірки rollback
        # raise ValueError("Штучна помилка")
        
        db.session.commit()
        print("Транзакція успішна!")
    except Exception as e:
        db.session.rollback()
        print(f"Помилка! Транзакцію скасовано: {e}")

if __name__ == '__main__':
    app.run(debug=True)