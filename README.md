# API de Boletins Escolares — Grupo 10 (Escola / Notas)

## Integrantes
* [Nome Completo do Integrante 1] — Líder / Integrador
* [Nome Completo do Integrante 2] — Modelagem
* [Nome Completo do Integrante 3] — API
* [Nome Completo do Integrante 4] — Qualidade
* [Nome Completo do Integrante 5] — Documentação

## Descrição do Problema
A secretaria escolar precisa lançar as notas e faltas dos alunos por disciplina e acompanhar quem está cursando, aprovado ou reprovado. Esta API REST permite gerenciar os boletins, filtrar registros por disciplina ou situação e executar o fechamento automático, que calcula a média e define a aprovação (`média >= 6` e `faltas < 25`), impedindo que um boletim já encerrado seja fechado novamente.

## Tecnologias Utilizadas
* Python 3
* Django
* Django REST Framework (DRF)
* SQLite

## Como Instalar e Rodar

1. Clone o repositório e entre na pasta do projeto:

    git clone [URL_DO_REPOSITORIO_GITHUB]
    cd [NOME_DA_PASTA_DO_PROJETO]

2. Crie e ative o ambiente virtual (`venv`):

* **Windows:**

    python -m venv venv
    venv\Scripts\activate

* **Linux / macOS:**

    python3 -m venv venv
    source venv/bin/activate

3. Instale as dependências:

    pip install -r requirements.txt

4. Aplique as migrações do banco de dados:

    python manage.py makemigrations
    python manage.py migrate

5. Crie um superusuário para acesso ao painel `/admin/` (não informe a senha aqui):

    python manage.py createsuperuser

6. Inicie o servidor local:

    python manage.py runserver

A API estará disponível em `http://127.0.0.1:8000/api/boletins/` e o painel administrativo em `http://127.0.0.1:8000/admin/`.

## Endpoints da API

| Verbo | Rota | Descrição | Status de Sucesso / Erro |
| :--- | :--- | :--- | :--- |
| `GET` | `/api/boletins/` | Lista todos os boletins (suporta `?disciplina=` e `?situacao=`) | `200 OK` |
| `POST` | `/api/boletins/` | Cria um novo boletim (inicia como `cursando`) | `201 Created` / `400 Bad Request` |
| `GET` | `/api/boletins/{id}/` | Detalha um boletim específico pelo ID | `200 OK` / `404 Not Found` |
| `PUT` | `/api/boletins/{id}/` | Substitui todos os campos editáveis de um boletim | `200 OK` / `400` / `404` |
| `PATCH` | `/api/boletins/{id}/` | Atualiza parcialmente campos de um boletim | `200 OK` / `400` / `404` |
| `DELETE` | `/api/boletins/{id}/` | Remove um boletim | `204 No Content` / `404 Not Found` |
| `POST` | `/api/boletins/{id}/fechar/` | Calcula a média, verifica faltas e fecha o boletim | `200 OK` / `409 Conflict` / `404` |
| `GET` | `/api/boletins/resumo/` | Rota auxiliar que retorna o resumo/total de boletins | `200 OK` / `405 Method Not Allowed` |

## Exemplos de Requisição e Resposta (JSON)

### 1. Criar Boletim — `POST /api/boletins/`
**Requisição:**

    {
      "aluno_nome": "Joao Silva",
      "disciplina": "Matematica",
      "nota1": 8.0,
      "nota2": 7.0,
      "faltas": 4
    }

**Resposta (`201 Created`):**

    {
      "id": 1,
      "aluno_nome": "Joao Silva",
      "disciplina": "Matematica",
      "nota1": 8.0,
      "nota2": 7.0,
      "faltas": 4,
      "situacao": "cursando",
      "data_criacao": "2026-12-03T11:00:00-03:00"
    }

**Exemplo de erro de validação (`400 Bad Request`):**

    {
      "nota1": [
        "A nota deve estar entre 0 e 10."
      ]
    }

### 2. Listar Boletins (com filtros) — `GET /api/boletins/`
**Exemplo de URL com filtro:** `GET /api/boletins/?disciplina=Matematica&situacao=cursando`

**Resposta (`200 OK`):**

    [
      {
        "id": 1,
        "aluno_nome": "Joao Silva",
        "disciplina": "Matematica",
        "nota1": 8.0,
        "nota2": 7.0,
        "faltas": 4,
        "situacao": "cursando",
        "data_criacao": "2026-12-03T11:00:00-03:00"
      }
    ]

### 3. Detalhar Boletim — `GET /api/boletins/1/`
**Resposta (`200 OK`):**

    {
      "id": 1,
      "aluno_nome": "Joao Silva",
      "disciplina": "Matematica",
      "nota1": 8.0,
      "nota2": 7.0,
      "faltas": 4,
      "situacao": "cursando",
      "data_criacao": "2026-12-03T11:00:00-03:00"
    }

**Resposta para ID inexistente (`404 Not Found`):**

    {
      "detail": "Não encontrado."
    }

### 4. Substituir Boletim — `PUT /api/boletins/1/`
**Requisição:**

    {
      "aluno_nome": "Joao Silva",
      "disciplina": "Matematica",
      "nota1": 6.5,
      "nota2": 7.5,
      "faltas": 6
    }

**Resposta (`200 OK`):**

    {
      "id": 1,
      "aluno_nome": "Joao Silva",
      "disciplina": "Matematica",
      "nota1": 6.5,
      "nota2": 7.5,
      "faltas": 6,
      "situacao": "cursando",
      "data_criacao": "2026-12-03T11:00:00-03:00"
    }

### 5. Atualizar Parcialmente — `PATCH /api/boletins/1/`
**Requisição:**

    {
      "faltas": 5
    }

**Resposta (`200 OK`):**

    {
      "id": 1,
      "aluno_nome": "Joao Silva",
      "disciplina": "Matematica",
      "nota1": 6.5,
      "nota2": 7.5,
      "faltas": 5,
      "situacao": "cursando",
      "data_criacao": "2026-12-03T11:00:00-03:00"
    }

### 6. Fechar Boletim (Regra de Negócio) — `POST /api/boletins/1/fechar/`
**Requisição:** sem corpo JSON.

**Resposta (`200 OK`):**

    {
      "id": 1,
      "media": 7.0,
      "situacao": "aprovado"
    }

**Resposta ao tentar fechar novamente (`409 Conflict`):**

    {
      "erro": "Boletim já fechado."
    }

### 7. Rota Auxiliar — `GET /api/boletins/resumo/`
**Resposta (`200 OK`):**

    {
      "total_boletins": 1
    }

### 8. Remover Boletim — `DELETE /api/boletins/1/`
**Resposta:** `204 No Content` (sem corpo na resposta).

## Testes e Coleção de Requisições
* A coleção de requisições exportada (Postman / Insomnia / Thunder Client) está disponível neste repositório em: `[docs/colecao_boletins.json]`.
* Caso opte por incluir evidências visuais, adicione os prints dos testes na pasta `docs/prints/` e referencie-os aqui.
```[cite: 1, 2, 3, 4, 6]

