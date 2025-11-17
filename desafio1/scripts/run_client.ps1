# Build da imagem do client e execução
Write-Host "Build da imagem d1-client..."
cd ../client
docker build -t d1-client .

Write-Host "Subindo container do client..."
docker run --rm --name client --network rede-desafio1 d1-client
