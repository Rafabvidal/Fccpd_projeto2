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

## DESAFIO 2

    Passo a passo:
    
    1. Para criar o volume para armazenar os dados usei:
        docker volume create volume_desafio2
        
        e para verificar:
        docker volume ls

![Criando o volume](./desafio2/criacao_volume.png)

    2. Para subir o primeiro container (postgres1):

         docker run -d --name postgres1 \
        -e POSTGRES_USER=rafae \
        -e POSTGRES_PASSWORD=admin \
        -e POSTGRES_DB=desafio2 \
        -p 5432:5432 \
        -v volume_desafio2:/var/lib/postgresql/data \
        postgres:16-alpine

        verificar se está rodando:
        docker ps

![Subindo o primeiro container](./desafio2/Subindo_primeiro_container_postgres1.png)
    
    3. Criar a tabela:
        Entrei no banco:

        docker exec -it postgres1 psql -U rafae -d desafio2

        Executei:

        CREATE TABLE IF NOT EXISTS clientes (
            id SERIAL PRIMARY KEY,
            nome VARCHAR(100),
            email VARCHAR(100)
        );

        INSERT INTO clientes (nome, email) VALUES
            ('Maria Silva', 'maria@inventado.com'),
            ('João Souza', 'joao@inventado.com'),
            ('Ana Costa', 'ana@inventado.com');

        SELECT * FROM clientes;

        A saida que obtive, que era a esperada:

        id |    nome     |        email
        ----+-------------+---------------------
        1 | Maria Silva | maria@inventado.com
        2 | João Souza  | joao@inventado.com
        3 | Ana Costa   | ana@inventado.com

        Sair do psql:

        \q

![Criando o banco de dados](./desafio2/criacao_bd.png)

    4. Removi o container mas mantendo o volume:

        docker stop postgres1
        docker rm postgres1

        Chequei se o volume permaneceu:

        docker volume ls

![Removendo o container](./desafio2/remocao_container.png)
    
    5. Subi o segundo container, postgres2, usando o mesmo volume:

        docker run -d --name postgres2 \
        -e POSTGRES_USER=rafae \
        -e POSTGRES_PASSWORD=admin \
        -e POSTGRES_DB=desafio2 \
        -p 5433:5432 \
        -v volume_desafio2:/var/lib/postgresql/data \
        postgres:16-alpine

    6. Verifiquei a persistência dos dados:

        Entrei no segundo container:
        docker exec -it postgres2 psql -U rafae -d desafio2

        Consultei os dados:
        SELECT * FROM clientes;


        Saída que tive e esperada (os mesmos 3 registros):

        id |    nome     |        email
        ----+-------------+---------------------
        1 | Maria Silva | maria@inventado.com
        2 | João Souza  | joao@inventado.com
        3 | Ana Costa   | ana@inventado.com

![Checando a persistencia dos dados](./desafio2/persistencia_dados.png)


