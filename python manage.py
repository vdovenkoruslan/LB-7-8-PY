from library.models import Author, Book, Category
from django.db.models import Q, Avg, Count

# 1. CRUD: Створення
author = Author.objects.create(name="Тарас Шевченко")
cat1 = Category.objects.create(name="Поезія")
book = Book.objects.create(title="Кобзар", author=author, price=150.00)
book.categories.add(cat1)

# 2. Фільтрація, Q-об'єкти та exclude
# Знайти книги, де в назві є 'Кобзар' АБО ціна менше 200, виключаючи категорію 'Проза'
books = Book.objects.filter(Q(title__icontains='Кобзар') | Q(price__lt=200)).exclude(categories__name='Проза')

# 3. Агрегація та анотація
# Анотація: кількість книг у кожного автора
authors_with_counts = Author.objects.annotate(book_count=Count('books'))
# Агрегація: середня ціна всіх книг
avg_price = Book.objects.aggregate(Avg('price'))

# 4. Оптимізація (select_related для FK, prefetch_related для M2M)
optimized_books = Book.objects.select_related('author').prefetch_related('categories').all()
for b in optimized_books:
    print(b.title, b.author.name, [c.name for c in b.categories.all()])