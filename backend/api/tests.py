from django.contrib.auth import get_user_model
from django.test import TestCase
from rest_framework.authtoken.models import Token


class TaskAuthenticationTests(TestCase):
    def test_unknown_token_is_rejected(self):
        response = self.client.get('/api/tasks/', HTTP_AUTHORIZATION='Token synthetic-invalid')
        self.assertEqual(response.status_code, 401)
        self.assertEqual(response['WWW-Authenticate'], 'Token')

    def test_anonymous_and_authenticated_access(self):
        self.assertEqual(self.client.get('/api/tasks/').status_code, 200)
        user = get_user_model().objects.create_user(username='pilot')
        token = Token.objects.create(user=user)
        response = self.client.get('/api/tasks/', HTTP_AUTHORIZATION=f'Token {token.key}')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.wsgi_request.user, user)
