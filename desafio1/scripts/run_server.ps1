# Build da imagem do servidor e execução
Write-Host "Build da imagem d1-server..."
cd ../server
docker build -t d1-server .

Write-Host "Subindo container do servidor..."
docker run --rm --name server --network rede-desafio1 -p 8080:8080 d1-server
