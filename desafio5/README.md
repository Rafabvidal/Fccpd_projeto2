# Desafio 5 — Microsserviços com API Gateway

## Objetivo

Criar uma arquitetura com dois microsserviços independentes (usuários e pedidos) e um API Gateway funcionando como ponto único de entrada para os clientes. Todos os serviços rodam em containers Docker orquestrados por `docker-compose`.


## Arquitetura

### Serviços

- users_service
  - Fornece dados de usuários.
  - Endpoint principal: `GET /users`
  - Exemplo de resposta:
    
    [
      {"id": 1, "nome": "Ana Silva", "email": "ana@example.com"},
      {"id": 2, "nome": "Bruno Souza", "email": "bruno@example.com"}
    ]

- orders_service
  - Fornece dados de pedidos.
  - Endpoint principal: `GET /orders`
  - Exemplo de resposta:
    [
      {"id": 101, "user_id": 1, "descricao": "Pedido de notebook", "status": "enviado"}
    ]

- gateway
  - Ponto único de entrada da arquitetura.
  - Endpoints:
    - `GET /users` - encaminha para `users_service`
    - `GET /orders` - encaminha para `orders_service`

Todos os serviços estão na mesma rede Docker interna. O gateway acessa os micros por DNS Docker (`users_service`, `orders_service`).

## Endpoints do Gateway

- `GET /health`  
  Verifica se o gateway está no ar.

- `GET /users`  
  Retorna a lista de usuários, consumindo o `users_service`.

- `GET /orders`  
  Retorna a lista de pedidos, consumindo o `orders_service`.

## Para rodar e testar:

1. Build das imagens:
  docker compose build

2. Subir os containers:
  docker compose up

Em outro terminal:

3. Testes:
  curl http://localhost:8080/health

  ![gatewat](./gateway.png)

  curl http://localhost:8080/users

  ![users](./users.png)

  curl http://localhost:8080/orders

  ![orders](./orders.png)

4. Para parar:
  docker compose down