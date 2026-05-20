from django.db import models

class Author(models.Model):
    name = models.CharField(max_length=100, verbose_name="Ім'я автора")
    birth_date = models.DateField(null=True, blank=True)

    class Meta:
        ordering = ['name']
        verbose_name = "Автор"
        verbose_name_plural = "Автори"

    def __str__(self):
        return self.name

class AuthorProfile(models.Model):
    # OneToOneField: кожен автор має лише один профіль.
    # on_delete=CASCADE: при видаленні автора його профіль також видаляється.
    author = models.OneToOneField(Author, on_delete=models.CASCADE, related_name='profile')
    bio = models.TextField(verbose_name="Біографія")
    website = models.URLField(blank=True)

    class Meta:
        verbose_name = "Профіль автора"

    def __str__(self):
        return f"Профіль: {self.author.name}"

class Category(models.Model):
    name = models.CharField(max_length=50, unique=True)

    class Meta:
        verbose_name = "Категорія"

    def __str__(self):
        return self.name

class Book(models.Model):
    title = models.CharField(max_length=200, verbose_name="Назва книги")
    # ForeignKey: один автор може мати багато книг.
    # on_delete=PROTECT: забороняє видаляти автора, якщо у нього є книги.
    author = models.ForeignKey(Author, on_delete=models.PROTECT, related_name='books')
    # ManyToManyField: книга може мати багато категорій, а категорія - багато книг.
    categories = models.ManyToManyField(Category, related_name='books')
    price = models.DecimalField(max_digits=6, decimal_places=2, default=0.00)

    class Meta:
        ordering = ['-id']
        verbose_name = "Книга"

    def __str__(self):
        return self.title