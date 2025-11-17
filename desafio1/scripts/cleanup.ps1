# Para containers (se ainda estiverem rodando) e remove rede
Write-Host "Parando containers (se existirem)..."
docker stop server 2>$null
docker stop client 2>$null

Write-Host "Removendo rede rede-desafio1 (se existir)..."
docker network rm rede-desafio1 2>$null

Write-Host "Limpeza concluída."
