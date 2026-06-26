from http import HTTPStatus

from django.contrib.auth.models import AbstractUser
from django.contrib.auth.forms import AuthenticationForm
from django.http.response import HttpResponseRedirect
from django.template.response import TemplateResponse
from django.test import Client
from django.urls import reverse
from pytest import fixture


@fixture(scope='module')
def login_path() -> str:
    return reverse('login')


def test_get_login(client: Client, login_path: str):
    response = client.get(login_path)

    assert response.status_code == HTTPStatus.OK
    assert isinstance(response, TemplateResponse)
    assert response.context_data is not None
    form = response.context_data.get('form')
    assert isinstance(form, AuthenticationForm)
    assert form.is_valid() is False



def test_post_login(client: Client, login_path: str, admin_user: AbstractUser):
    '''Após login deve ser redirecionado para `next`'''
    data = {
        'username': admin_user.username,
        'password': 'password',
        'next': '/',
    }
    response = client.post(login_path, data)

    assert response.status_code == HTTPStatus.FOUND
    assert isinstance(response, HttpResponseRedirect)
    assert response.url == '/'
    assert response.headers.get('location') == '/'


def test_post_login_invalid(client: Client, login_path: str, admin_user: AbstractUser):
    data = {
        'username': admin_user.username,
        'password': 'invalid_password',
        'next': '/',
    }
    response = client.post(login_path, data)

    assert response.status_code == HTTPStatus.OK
    assert isinstance(response, TemplateResponse)
    assert response.context_data is not None
    form = response.context_data.get('form')
    assert isinstance(form, AuthenticationForm)
    assert form.is_valid() is False
    assert len(form.errors) > 0
