# Desafio 2 — Volumes e Persistência

## Objetivo
    Demonstrar a persistência de dados em containers Docker utilizando volumes.

## Descrição da Solução

    A solução consiste em utilizar um volume Docker nomeado volume_desafio2 para armazenar os arquivos de dados do PostgreSQL de forma persistente. Para demonstrar isso, dois containers distintos são utilizados em momentos diferentes.

    O primeiro container é responsável por criar a tabela e inserir os registros iniciais. Em seguida, ele é removido completamente. Depois, um segundo container é iniciado utilizando o mesmo volume, permitindo acessar exatamente os mesmos dados gravados anteriormente.

    Assim, podemos observar que:
    - Containers são descartáveis
    - Volumes são persistentes
    - Bancos de dados podem sobreviver ao ciclo de vida dos containers

## Arquitetura e Componentes utilizados

    A solução utiliza dois containers PostgreSQL independentes que compartilham um volume Docker nomeado volume_desafio2, montado no diretório padrão de dados do PostgreSQL (/var/lib/postgresql/data). Isso garante que os arquivos do banco permaneçam armazenados fora do ciclo de vida dos containers.

    A rede utilizada é a padrão do Docker (bridge). Para evitar conflitos, cada container expõe a porta interna 5432 mapeada para portas diferentes no host:
        postgres1 - 5432:5432
        postgres2 - 5433:5432

    Arquitetura baseada nos seguintes elementos:

        - Volume único (volume_desafio2) responsável por armazenar os dados do banco
        - Containers distintos, que podem ser removidos ou recriados sem perda de dados, desde que o volume continue existente
        - Persistência garantida, pois o volume mantém o conteúdo do banco mesmo após a exclusão do container que o utilizou

    Componentes:
    - PostgreSQL (imagem oficial postgres:16-alpine)
    - Docker Engine
    - Volume Docker (volume_desafio2) para persistência
    - 2 containers independentes:
        postgres1 - grava os dados
        postgres2 - lê os dados gravados anteriormente

## Passo a passo
    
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