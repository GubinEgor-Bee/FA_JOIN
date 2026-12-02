import pytest
from django.urls import reverse


@pytest.mark.django_db
class TestToggleFavorite:
    def test_add_favorite(self, authenticated_client, project):
        url = reverse('project:toggle_favorite', kwargs={'project_id': project.id})
        response = authenticated_client.post(url)
        assert response.status_code == 200
        assert response.json()['favorited'] is True

    def test_remove_favorite(self, authenticated_client, user, project):
        user.favorites.add(project)
        url = reverse('project:toggle_favorite', kwargs={'project_id': project.id})
        response = authenticated_client.post(url)
        assert response.json()['favorited'] is False

    def test_requires_login(self, client, project):
        url = reverse('project:toggle_favorite', kwargs={'project_id': project.id})
        response = client.post(url)
        assert response.status_code == 401


@pytest.mark.django_db
class TestToggleParticipate:
    def test_add_participant(self, authenticated_client, project):
        url = reverse('project:toggle_participate', kwargs={'project_id': project.id})
        response = authenticated_client.post(url)
        assert response.status_code == 200
        assert response.json()['participant'] is True

    def test_remove_participant(self, authenticated_client, user, project):
        project.participants.add(user)
        url = reverse('project:toggle_participate', kwargs={'project_id': project.id})
        response = authenticated_client.post(url)
        assert response.json()['participant'] is False