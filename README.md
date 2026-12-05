# Supervisório da Fábrica — Dash Interativo

Aplicação simples para aula de APIs composta por uma **API REST em Flask** (gerenciada com Poetry) e um **painel supervisório em `index.html`** (HTML, CSS e JavaScript puro + Chart.js via CDN) para monitorar leituras de motores em tempo real e enviar requisições `POST` em JSON.

---

## Estrutura do Projeto

```text
dash-interativo/
├── index.html                   # Front-end supervisório (HTML, CSS e JS puro)
├── API_Test.http                # Exemplos de requisições HTTP para testes no PyCharm
├── pyproject.toml               # Dependências e configuração do Poetry
├── poetry.lock                  # Versões travadas das dependências
├── src/
│   └── dash_interativo/
│       ├── __init__.py
│       └── app.py               # Servidor Flask com rotas /leitura e /listar
└── tests/
```

---

## API Flask (`src/dash_interativo/app.py`)

A API usa **Flask** e **Flask-CORS** (permitindo chamadas diretas do navegador) e armazena as leituras em memória na lista `base_dados`.

### Requisitos e Instalação

- Python `>=3.14,<4.0`
- [Poetry](https://python-poetry.org/)

```bash
poetry install
```

### Como Rodar o Servidor

Para rodar localmente liberando acesso na rede local (`0.0.0.0:5000`):

```bash
poetry run flask --app dash_interativo.app run --host=0.0.0.0 --port=5000
```

Ou executando o arquivo diretamente:

```bash
poetry run python src/dash_interativo/app.py
```

### Rotas Disponíveis

#### 1. `POST /leitura`
Recebe uma leitura em formato JSON e adiciona na lista em memória (`base_dados`).

**Exemplo de corpo (JSON):**
```json
{
  "motor": "Motor Ana",
  "corrente": 4.2,
  "temperatura": 55
}
```

**Resposta (`200 OK`):**
```json
{
  "mensagem": "dados recebidos"
}
```

**Exemplo com `curl`:**
```bash
curl -X POST http://127.0.0.1:5000/leitura \
  -H "Content-Type: application/json" \
  -d '{"motor": "Motor Ana", "corrente": 4.2, "temperatura": 55}'
```

#### 2. `GET /listar`
Retorna em JSON todas as leituras recebidas até o momento.

**Exemplo de resposta (`200 OK`):**
```json
[
  {
    "motor": "Motor Ana",
    "corrente": 4.2,
    "temperatura": 55
  }
]
```

> **Observação:** como os dados ficam em memória, ao reiniciar o servidor Flask a lista volta vazia.

---

## Painel Supervisório (`index.html`)

O arquivo `index.html` funciona de forma independente (basta abrir diretamente no navegador, sem precisar de build ou frameworks) e possui quatro seções principais:

1. **Envio Manual de Leitura (`POST` JSON) — no topo da página:**
   - Permite escolher rapidamente o PC de destino na rede da sala no formato `http://10.87.39.?:8000/leitura` (alterando apenas o último octeto de `1` a `255`) ou marcar **"Usar meu local (127.0.0.1:5000)"**.
   - Traz pré-selecionados os campos **Motor**, **Temperatura (°C)** e **Corrente Elétrica (A)** com checkboxes para habilitar/desabilitar cada chave.
   - Mostra uma **pré-visualização em tempo real** do endereço e do payload JSON que será enviado e atualiza o painel imediatamente após o envio.

2. **Cartões de Última Leitura por Motor:**
   - Agrupa as leituras pelo nome do motor e exibe em destaque a **última temperatura e corrente** recebidas de cada um.
   - Muda automaticamente a cor do cartão conforme a temperatura:
     - **Verde (`Normal`):** até `70 °C`
     - **Amarelo (`Atenção`):** acima de `70 °C` até `80 °C`
     - **Vermelho (`Crítico`):** acima de `80 °C`

3. **Gráfico de Histórico de Temperatura (Chart.js via CDN):**
   - Gráfico de linha exibindo a evolução da temperatura de cada motor ao longo das leituras, com uma cor por motor.
   - Inclui uma **linha horizontal tracejada vermelha em `80 °C`** destacando o limite crítico.

4. **Tabela de Todas as Leituras:**
   - Lista o histórico completo de leituras recebidas (`#`, `Motor`, `Corrente (A)` e `Temperatura (°C)`).

### Atualização Automática e Configuração da URL

O `index.html` consulta `GET /listar` automaticamente a cada **2 segundos** (`INTERVALO_MS = 2000`).

Para apontar o painel para outro servidor (local, IP da rede ou túnel público como Cloudflare Tunnel), altere a constante `API_URL` dentro da tag `<script>` em `index.html`:

```javascript
const API_URL = "http://127.0.0.1:5000/listar";
```
