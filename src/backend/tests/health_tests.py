from http import HTTPStatus

from django.test import Client
from django.urls import reverse
from django.http.response import JsonResponse


def test_health(client: Client):
    _url = reverse('healthcheck')
    response = client.get(_url)

    assert response.status_code == HTTPStatus.OK
    assert isinstance(response, JsonResponse)
    assert response.json() == {'status': 'ok'}
