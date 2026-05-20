import pytest
from library.models import Author

# Фікстура для Django
@pytest.fixture
def django_test_author(db):
    return Author.objects.create(name="Леся Українка")