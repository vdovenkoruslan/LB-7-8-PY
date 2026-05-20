import pytest
from unittest.mock import patch, MagicMock
from library.models import Author, Category, Book

# 1. Параметризований тест
@pytest.mark.django_db
@pytest.mark.parametrize("cat_name", ["Фантастика", "Детектив", "Наука"])
def test_category_creation(cat_name):
    cat = Category.objects.create(name=cat_name)
    assert cat.name == cat_name
    assert str(cat) == cat_name

# 2. Тест __str__ моделі
@pytest.mark.django_db
def test_author_str(django_test_author):
    assert str(django_test_author) == "Леся Українка"

# 3. Тест значень за замовчуванням
@pytest.mark.django_db
def test_book_default_price(django_test_author):
    book = Book.objects.create(title="Лісова пісня", author=django_test_author)
    assert book.price == 0.00

# Завдання 7: Мок-тестування
# Підміна зовнішньої залежності (імітація HTTP-запиту)
@patch('requests.get')
def test_external_api_mock(mock_get):
    # Налаштовуємо мок повертати певний статус
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {"status": "ok"}
    mock_get.return_value = mock_response

    import requests
    response = requests.get("https://fakeapi.com/data")
    
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
    mock_get.assert_called_once_with("https://fakeapi.com/data")

# Підміна внутрішньої залежності (datetime)
@patch('library.utils.datetime') # Припустимо, у нас є модуль utils.py
def test_internal_datetime_mock(mock_datetime):
    from datetime import datetime
    mock_datetime.now.return_value = datetime(2026, 1, 1)
    
    assert mock_datetime.now().year == 2026