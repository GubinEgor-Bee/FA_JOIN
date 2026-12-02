# conftest.py (в корне, рядом с manage.py)
import os
import django
import pytest
from django.contrib.auth import get_user_model
from projects.models import Project


os.environ['DJANGO_SETTINGS_MODULE'] = 'team_finder.settings'
os.environ['POSTGRES_HOST'] = 'localhost'
os.environ['POSTGRES_PORT'] = '5433'
django.setup()


User = get_user_model()


@pytest.fixture
def user(db):
    return User.objects.create_user(
        email="testuser@example.com",
        name="Test",
        surname="User",
        phone="+79991234567",
        password="testpass123",
    )


@pytest.fixture
def second_user(db):
    return User.objects.create_user(
        email="second@example.com",
        name="Second",
        surname="User",
        phone="+79990001122",
        password="testpass123",
    )


@pytest.fixture
def admin_user(db):
    return User.objects.create_superuser(
        email="admin@example.com",
        name="Admin",
        surname="Adminov",
        phone="+79997654321",
        password="adminpass123",
    )


@pytest.fixture
def authenticated_client(client, user):
    client.login(email="testuser@example.com", password="testpass123")
    return client


@pytest.fixture
def project(db, user):
    return Project.objects.create(
        name="Test Project",
        description="Test Description",
        owner=user,
        status="open",
    )
