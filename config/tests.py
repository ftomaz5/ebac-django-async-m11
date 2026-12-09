from django.test import SimpleTestCase
from django.urls import reverse


class CalculoAsyncTest(SimpleTestCase):
    async def test_get_retorna_resultado(self):
        response = await self.async_client.get(reverse("calcular"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"resultado": 42})
