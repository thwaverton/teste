# API de Gestão de Processos Jurídicos

## 📌 Visão Geral
API REST simples para cadastro, listagem, atualização e remoção de processos jurídicos internos. Focada em simplicidade e clareza de código.

## ⚙️ Tecnologias Usadas
*   **Python 3**: Linguagem robusta e legível.
*   **Flask**: Micro-framework leve e flexível.
    *   *Por quê?* Evita a complexidade excessiva de frameworks maiores (como Django) para um escopo simples, permitindo controle total sobre a arquitetura.

## 🚀 Como Rodar o Projeto

1.  **Pré-requisitos**: Python 3 instalado.
2.  **Configurar Ambiente Virtual** (Recomendado):
    ```bash
    python3 -m venv venv
    source venv/bin/activate  # Linux/Mac
    # venv\Scripts\activate   # Windows
    ```
3.  **Instalar Dependências**:
    ```bash
    pip install -r requirements.txt
    ```
4.  **Executar**:
    ```bash
    python main.py
    # Ou: flask run --port 5003
    ```
    A API estará rodando em `http://127.0.0.1:5003`.

## 🧪 Como Testar

Certifique-se que o servidor está rodando.

**Opção 1: Script Automatizado (Linux/Mac)**
Execute o script bash incluso que testa todos os endpoints:
```bash
chmod +x test_api.sh
./test_api.sh
```

**Opção 2: Teste Manual (cURL)**
```bash
# Criar Processo
curl -X POST http://127.0.0.1:5003/api/processos \
     -H "Content-Type: application/json" \
     -d '{"numero_processo": "001/2024", "parte_autora": "Ana", "parte_re": "Bia"}'
```

## 🧠 Decisões Técnicas

*   **Arquitetura em Camadas**:
    *   **Controller**: Recebe requisições HTTP e entrega respostas. Não contém regras de negócio.
    *   **Service**: Contém a lógica de negócio (ex: validação de unicidade) e orquestra o repositório.
    *   **Repository**: Abstrai o acesso aos dados. Se quisermos mudar para SQL no futuro, alteramos apenas aqui.
*   **Persistência em Memória**:
    *   Utilizado um Dicionário Python para armazenamento volátil, garantindo acesso rápido O(1) por ID.
    *   *Nota*: Os dados são perdidos ao reiniciar a aplicação.
*   **Injeção de Dependência Manual**:
    *   Realizada no `processo_controller.py` para manter as dependências claras sem usar frameworks complexos de DI.

## 📎 Referências
*   [Documentação Oficial do Flask](https://flask.palletsprojects.com/)
