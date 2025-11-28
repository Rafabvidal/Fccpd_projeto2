## DESAFIO 1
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

## DESAFIO 2

    Para limpar tudo quando finalizar, rodar:
    docker stop postgres2
    docker rm postgres2
    docker volume rm volume_desafio2

## DESAFIO 3
   1. Subir serviços
    docker compose up -d --build
    
    Para verificar:
    docker compose ps
    docker compose up -d --build

  3. Acessar aplicação:
    Abra http://localhost:8080/

  2. Encerrar os serviços 
    docker compose down -v

## DESAFIO 4

  Para rodar:
  docker-compose up --build
 
 Para testar:
 - Microsserviço A
    curl http://localhost:5003/users

- Microsserviço B
    curl http://localhost:5002/report


## DESAFIO 5

1. Build das imagens:
  docker compose build

2. Subir os containers:
  docker compose up

Em outro terminal:
3. Testes:
  curl http://localhost:8080/health

  curl http://localhost:8080/users

  curl http://localhost:8080/orders

4. Para parar:
  docker compose down