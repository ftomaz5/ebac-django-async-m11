import asyncio

from django.http import JsonResponse
from django.views.decorators.http import require_GET


@require_GET
async def calcular(request):
    print("Iniciando calculo assincrono", flush=True)
    await asyncio.sleep(0.2)  # Simula uma espera sem bloquear a view.
    resultado = 6 * 7
    print(f"Resultado: {resultado}", flush=True)
    return JsonResponse({"resultado": resultado})
