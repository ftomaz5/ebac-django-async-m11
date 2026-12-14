# EBAC | Módulo 11: Django assíncrono

Ao acessar `GET /calcular/`, a view imprime os números de 1 a 10, em ordem,
no **terminal em que o servidor está rodando**. Entre os números ela usa
`await sleep(1)`, que permite ao servidor atender outras operações enquanto
espera. A resposta JSON traz a contagem ao final.

## Como testar

```bash
python -m pip install -r requirements.txt
python manage.py test
python manage.py runserver 127.0.0.1:8001
```

Abra <http://127.0.0.1:8001/calcular/> e observe o terminal. O primeiro número
aparece assim que a view é acessada. Após o número 10, o navegador recebe
`{"contagem": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]}`.
