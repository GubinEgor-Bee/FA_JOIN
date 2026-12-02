# tests/test_views.py
import pytest
from django.urls import reverse


@pytest.mark.django_db
class TestUserDetail:
    def test_returns_200(self, client, user):
        url = reverse('users:detail', kwargs={'user_id': user.id})
        response = client.get(url)
        assert response.status_code == 200


@pytest.mark.django_db
class TestProjectList:
    def test_returns_200(self, client):
        url = reverse('project:list')
        response = client.get(url)
        assert response.status_code == 200