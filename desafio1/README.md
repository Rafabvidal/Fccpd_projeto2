# Desafio 1 — Containers em Rede (Docker)
Este desafio demonstra o uso de containers Docker que se comunicam entre si por meio de uma rede Docker customizada, cumprindo os requisitos de comunicação HTTP entre serviços isolados.

## Objetivo

    Criar dois containers que se comunicam através de uma rede Docker personalizada:

    - Servidor Web rodando Flask na porta 8080
    - Cliente realizando requisições HTTP periódicas utilizando requests
    - Ambos conectados a uma rede Docker nomeada
    - Exibir logs da comunicação

# Arquitetura

A arquitetura consiste em dois serviços independentes:

desafio1/
 ├── server/
 │    ├── app.py
 │    ├── requirements.txt
 │    └── Dockerfile
 ├── client/
 │    ├── client.py
 │    ├── requirements.txt
 │    └── Dockerfile
 ├── scripts/
 │    ├── create_network.ps1
 │    ├── run_server.ps1
 │    ├── run_client.ps1
 │    └── cleanup.ps1
 └── README.md

    Server (Flask)

        - Expõe rota: /ping
        - Retorna JSON com timestamp e status
        - Porta exposta: 8080
        
    Client (Python)

    - Loop infinito
    - A cada 5 segundos faz GET http://server:8080/ping
    - Mostra no terminal a resposta do servidor

    Rede Docker

        Criada manualmente: rede-desafio1


## Fluxo de Comunicação

    - O container do servidor sobe com o nome server
    - O cliente sobe com o nome client
    - O cliente faz requisições para:
        http://server:8080/ping
    - O servidor registra os acessos:
        172.18.0.3 - - "GET /ping HTTP/1.1" 200
    - Logs confirmam que a comunicação está funcional

## Para executar:
1. Criar a rede Docker:
    No powershell inserir os comandos:
    cd desafio1
    cd scripts
    .\create_network.ps1

2. Subir o servidor:
    .\run_server.ps1

3. Em outro terminal, subir o client:
    cd desafio1
    cd scripts
    .\run_client.ps1

4. Para limpar:
    cleanup.ps1