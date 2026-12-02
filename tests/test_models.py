# tests/test_models.py
import pytest
from django.contrib.auth import get_user_model
from projects.models import Project

User = get_user_model()


@pytest.mark.django_db
class TestUserModel:
    def test_create_user(self):
        user = User.objects.create_user(
            email='new@example.com',
            name='New',
            surname='User',
            phone='+79991234567',
            password='testpass',
        )
        assert user.email == 'new@example.com'
        assert user.is_active is True
        assert user.check_password('testpass') is True

    def test_str_method(self, user):
        assert str(user) == user.email


@pytest.mark.django_db
class TestProjectModel:
    def test_create_project(self, user):
        project = Project.objects.create(name='P1', owner=user)
        assert project.name == 'P1'
        assert project.owner == user
        assert project.status == 'open'  # default

    def test_owned_projects(self, user):
        Project.objects.create(name='P1', owner=user)
        Project.objects.create(name='P2', owner=user)
        assert user.owned_projects.count() == 2

    def test_participants(self, user, second_user):
        project = Project.objects.create(name='P', owner=user)
        project.participants.add(second_user)
        assert second_user in project.participants.all()