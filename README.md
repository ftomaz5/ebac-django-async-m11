# EBAC - Modulo 11: Django assincrono

A rota GET /calcular/ usa async def e await asyncio.sleep(0.2)
para simular uma espera. O calculo 6 * 7 aparece no terminal e
a rota retorna {"resultado": 42} em JSON.

Para testar localmente, execute:

    python -m pip install -r requirements.txt
    python manage.py test
    python manage.py migrate
    python manage.py runserver 127.0.0.1:8001

Abra http://127.0.0.1:8001/calcular/. Projeto para desenvolvimento local.
