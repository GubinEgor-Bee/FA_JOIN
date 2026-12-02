# tests/test_forms.py
import pytest
from users.forms import UserRegisterForm


@pytest.mark.django_db
class TestUserRegisterForm:
    def test_valid(self):
        form = UserRegisterForm(data={
            'email': 'new@example.com',
            'name': 'New',
            'surname': 'User',
            'phone': '+79991234567',
            'password': 'secret123',
        })
        assert form.is_valid() is True

    def test_duplicate_email(self, user):
        form = UserRegisterForm(data={
            'email': user.email,
            'name': 'New',
            'surname': 'User',
            'phone': '+79990000000',
            'password': 'secret123',
        })
        assert form.is_valid() is False
        assert 'email' in form.errors

    def test_blank_fields(self):
        form = UserRegisterForm(data={})
        assert form.is_valid() is False
        assert 'email' in form.errors
        assert 'name' in form.errors