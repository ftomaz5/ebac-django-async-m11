from asyncio import sleep

from django.http import JsonResponse
from django.views.decorators.http import require_GET


@require_GET
async def calcular(request):
    """Conta de 1 a 10 no terminal assim que a rota é acessada."""
    print("Iniciando contagem assíncrona:", flush=True)
    contagem = []
    for numero in range(1, 11):
        contagem.append(numero)
        print(numero, flush=True)
        if numero < 10:
            await sleep(1)

    print("Contagem concluída.", flush=True)
    return JsonResponse({"contagem": contagem})
