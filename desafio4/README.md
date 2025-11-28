# Desafio 4 — Microsserviços Independentes

## Objetivo

Criar dois microsserviços independentes que se comunicam via HTTP, cada um com seu próprio container Docker.

- Microsserviço A: fornece uma lista de usuários em JSON.
- Microsserviço B: consome o serviço A via HTTP e exibe frases combinadas, do tipo:
  "Usuário X ativo desde Y."

## Arquitetura

A solução utiliza dois serviços Flask, cada um com seu próprio Dockerfile, orquestrados por um `docker-compose`.

### Microsserviço A (service-a)

- Linguagem: Python + Flask
- Porta interna: 5000
- Responsabilidade: expor uma API simples com uma lista de usuários

    Endpoints:

    - `GET /`  
    Retorna mensagem simples de status do serviço.

    - `GET /users`  
    Retorna um JSON com a lista de usuários, por exemplo:
        json
        [
            {"id": 1, "nome": "Ana", "ativo_desde": "2021-01-15"},
            {"id": 2, "nome": "Laura", "ativo_desde": "2022-03-10"}
            {"id": 3, "nome": "Rafaela", "ativo_desde": "2020-07-01"}
        ]

### Microsserviço B (service-b)

- Linguagem: Python + Flask
- Porta interna: 5001
- Responsabilidade: chamar o microsserviço A via HTTP e montar frases com as informações dos usuários

    Endpoints:

    - `GET /` 

        - Faz uma requisição HTTP GET para o endpoint http://service-a:5000/users
        - Recebe a lista de usuários
        - Devolve um JSON com frases do tipo: 

            {
                "mensagem": "Microsserviço B - consumidores de usuários do serviço A",
                "frases": [
                    "Usuário Ana ativo desde 2021-01-15.",
                    "Usuário Bruno ativo desde 2022-03-10.",
                    "Usuário Carla ativo desde 2020-07-01."
             ]
            }
## Comunicação entre os Microsserviços

- Os containers compartilham a mesma rede Docker: desafio4_net
- Dentro dessa rede, o hostname do serviço A é service-a
- O Microsserviço B usa a variável de ambiente SERVICE_A_URL=http://service-a:5000/users para chamar o A via HTTP
- Não há API Gateway neste desafio: a comunicação é direta (service-b → service-a)

## Para rodar:

docker-compose up --build
 
 Para testar:

 - Microsserviço A
    curl http://localhost:5003/users

    ![Curl A](./desafio4/Curl_A.png)

- Microsserviço B
    curl http://localhost:5002/report

    ![Curl B](./desafio4/Curl_B.png)


![docker ps](./desafio4/docker_ps4.png)