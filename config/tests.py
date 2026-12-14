from unittest.mock import AsyncMock, call, patch

from django.test import SimpleTestCase
from django.urls import reverse


class ContagemAsyncTest(SimpleTestCase):
    async def test_get_conta_no_terminal_e_aguarda_sem_bloquear(self):
        with (
            patch("config.views.sleep", new_callable=AsyncMock) as espera,
            patch("builtins.print") as terminal,
        ):
            response = await self.async_client.get(reverse("calcular"))

        numeros = list(range(1, 11))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"contagem": numeros})
        self.assertEqual(espera.await_args_list, [call(1)] * 9)
        self.assertEqual(
            terminal.call_args_list,
            [
                call("Iniciando contagem assíncrona:", flush=True),
                *(call(numero, flush=True) for numero in numeros),
                call("Contagem concluída.", flush=True),
            ],
        )

    async def test_post_nao_inicia_contagem(self):
        with patch("config.views.sleep", new_callable=AsyncMock) as espera:
            response = await self.async_client.post(reverse("calcular"))

        self.assertEqual(response.status_code, 405)
        espera.assert_not_awaited()
