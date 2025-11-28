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
        