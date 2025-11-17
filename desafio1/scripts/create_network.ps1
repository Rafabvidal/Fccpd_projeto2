# Cria a rede apenas se ela ainda não existir
$networkName = "rede-desafio1"

$exists = docker network ls --format "{{.Name}}" | Where-Object { $_ -eq $networkName }

if (-not $exists) {
    Write-Host "Criando rede $networkName..."
    docker network create $networkName
} else {
    Write-Host "Rede $networkName já existe."
}
