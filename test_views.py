import pytest

@pytest.mark.django_db
def test_django_homepage(client):
    # Тестування позитивного сценарію (200 OK)
    response = client.get('/')
    assert response.status_code == 200

@pytest.mark.django_db
def test_django_not_found(client):
    # Тестування негативного сценарію (404 Not Found)
    response = client.get('/non-existent-url/')
    assert response.status_code == 404