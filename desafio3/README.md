# Desafio 3 — Docker Compose Orquestrando Serviços

## Objetivo

Usar Docker Compose para orquestrar múltiplos serviços dependentes (web, db, cache), configurando variáveis de ambiente, dependências e rede interna.

## Arquivos principais

- docker-compose.yml:
  Define os serviços web, db, cache, volumes, rede e dependências (depends_on)
- web/Dockerfile:
  Dockerfile da aplicação Flask, instala dependências e inicia o servidor com flask run
- web/app.py:
  Código da aplicação Flask que testa as conexões com Postgres e Redis
- web/requirements.txt
  Lista de dependências Python da aplicação

## Arquitetura

A aplicação é composta por 3 serviços:

1. web (Flask) 
   - Contêiner construído a partir de `web/Dockerfile`.  
   - Expõe a porta `5000` internamente e é mapeado para `8080` na máquina host.  
   - Lê configurações do Postgres e do Redis via variáveis de ambiente.  
   - Endpoints:
     - `GET /`  
       - Cria a tabela `visitas` no Postgres (se não existir).
       - Insere um novo registro.
       - Conta quantos registros existem na tabela.
       - Incrementa um contador no Redis chamado `contador_visitas`.
       - Retorna um JSON mostrando o status de Postgres e Redis.
     - `GET /health`  
       - Retorna `{"status": "ok"}` para checagem básica.

2. db (Postgres)
   - Usa a imagem oficial `postgres:16`.  
   - Configurada com:
     - `POSTGRES_DB=desafio3_db`
     - `POSTGRES_USER=rafae`
     - `POSTGRES_PASSWORD=admin`
   - Os dados são persistidos em um volume Docker chamado `pgdata_desafio3`.

3. cache (Redis)
   - Usa a imagem oficial `redis:7-alpine`.  
   - Configurada para usar `appendonly yes` para persistência.  
   - Os dados são armazenados no volume `redisdata_desafio3`.


## Comunicação entre serviços

- Todos os serviços estão na mesma rede interna `desafio3_net`.
- O serviço web acessa:
  - o Postgres usando o hostname `db` (nome do serviço) na porta padrão `5432`;
  - o Redis usando o hostname `cache` na porta `6379`.
- Isso é configurado via variáveis de ambiente no `docker-compose.yml`.

Exemplo de variáveis de ambiente no serviço `web`:

```yaml
environment:
  POSTGRES_HOST: db
  POSTGRES_DB: desafio3_db
  POSTGRES_USER: rafae
  POSTGRES_PASSWORD: admin
  REDIS_HOST: cache
  REDIS_PORT: 6379
```

## Para executar:
  1. Subir serviços
  docker compose up -d --build
  
  Para verificar:
  docker compose ps
  docker compose up -d --build

  3. Acessar aplicação:
    Abra http://localhost:8080/

  2. Encerrar os serviços 
    docker compose down -v

 Testando aplicação:

![Testando aplicação](./desafio3/TesteandoNoNavegador.png)

![Testando aplicação](./desafio3/TesteandoNoNavegador2.png)

![docker compose ps](./desafio3/dockerPs.png)

![Postgres](./desafio3/Postgres.png)