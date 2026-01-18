#!/bin/bash

BASE_URL="http://127.0.0.1:5003/api/processos"

echo "1. Criar Processo"
curl -X POST $BASE_URL \
     -H "Content-Type: application/json" \
     -d '{"numero_processo": "001/2024", "parte_autora": "João Silva", "parte_re": "Empresa X"}'
echo -e "\n"

echo "2. Listar Processos"
curl -X GET $BASE_URL
echo -e "\n"

echo "3. Buscar por ID (ID=1)"
curl -X GET $BASE_URL/1
echo -e "\n"

echo "4. Atualizar Status (ID=1)"
curl -X PATCH $BASE_URL/1/status \
     -H "Content-Type: application/json" \
     -d '{"status": "concluido"}'
echo -e "\n"

echo "5. Verificar Atualização (ID=1)"
curl -X GET $BASE_URL/1
echo -e "\n"

echo "6. Remover Processo (ID=1)"
curl -X DELETE $BASE_URL/1
echo -e "\n"

echo "7. Verificar Remoção (Listar)"
curl -X GET $BASE_URL
echo -e "\n"
