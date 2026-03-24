# SonarQube

O **SonarQube** é uma plataforma de código aberto usada para **inspeção contínua da qualidade do código-fonte**. Ele realiza análises estáticas para detectar **bugs, vulnerabilidades de segurança, code smells** e medir **cobertura de testes**. É amplamente usado em pipelines de **CI/CD** para garantir que o código cumpre com os padrões de qualidade definidos antes de ser implantado em produção.

---

## ✅ O que é o SonarQube?

### Principais Funcionalidades:

* **Análise estática de código** (sem executá-lo).
* Verifica:

  * Bugs
  * Vulnerabilidades
  * Code smells
  * Test coverage (cobertura de testes)
  * Duplicação de código
* Suporte a várias linguagens (Java, Python, JavaScript, etc.).
* Integração com ferramentas CI/CD (Jenkins, GitHub Actions, GitLab CI, etc.).

---

## 🧠 Como funciona o SonarQube?

1. **Código é enviado para o SonarScanner** (cliente CLI ou plugin que faz a análise).
2. O SonarScanner faz parsing e análise estática do código.
3. Ele envia os resultados para o **SonarQube Server**, que armazena e exibe as métricas.
4. A interface web permite visualizar:

   * Issues por severidade
   * Regressões de qualidade
   * Evolução histórica
   * Métricas por projeto/branch

---

## 🚀 Como criar um pipeline CI/CD com Python e SonarQube

Vou mostrar uma implementação simples com **GitHub Actions**, que é fácil e gratuita.

---

### 1. Estrutura do projeto

```
sonarqube/
├── app
│   └── calculadora.py
├── tests/
│   └── test_calculadora.py
├── requirements.txt
└── .github/
    └── workflows/
        └── ci.yaml
```

## Executando o pytest localmente

```bash
✗ coverage run -m pytest
========================================================================= test session starts ==========================================================================
platform linux -- Python 3.10.12, pytest-8.3.3, pluggy-1.5.0
rootdir: /home/rfahham/projetos/sonarqube
plugins: Faker-30.8.1, playwright-0.5.2, base-url-2.1.0
collected 5 items                                                                                                                                                      

tests/test_calculadora.py .....                                                                                                                                  [100%]

========================================================================== 5 passed in 0.08s ===========================================================================
```

---

### 2. Adicionar SonarQube ao projeto

#### a. Criar projeto no SonarQube

* Acesse: `http://localhost:9000` (ou instância cloud).
* Crie um projeto novo.
* Gere um **token de autenticação**.

#### b. Adicionar arquivo de configuração (opcional para Python):

Crie um `sonar-project.properties` na raiz:

```properties
sonar.projectKey=meu_projeto
sonar.projectName=Meu Projeto Python
sonar.sources=.
sonar.language=py
sonar.python.version=3.10
sonar.tests=tests
sonar.test.inclusions=tests/**
sonar.coverage.exclusions=**/__init__.py
sonar.login=SEU_TOKEN
```

---

### 3. CI/CD com GitHub Actions

#### `.github/workflows/ci.yml`:

```yaml
name: CI com SonarQube

on: [push, pull_request]

jobs:
  build:
    runs-on: ubuntu-latest

    steps:
      - name: Checkout do código
        uses: actions/checkout@v3

      - name: Configurar Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.10'

      - name: Instalar dependências
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements.txt
          pip install pytest coverage

      - name: Rodar testes e gerar cobertura
        run: |
          coverage run -m pytest
          coverage xml  # Gera arquivo coverage.xml para o Sonar

      - name: SonarQube Scanner
        uses: SonarSource/sonarqube-scan-action@master
        with:
          args: >
            -Dsonar.projectKey=meu_projeto
            -Dsonar.organization=meu_org
            -Dsonar.python.coverage.reportPaths=coverage.xml
        env:
          SONAR_TOKEN: ${{ secrets.SONAR_TOKEN }}
          SONAR_HOST_URL: ${{ secrets.SONAR_HOST_URL }}
```

> 🔐 Configure os segredos `SONAR_TOKEN` e `SONAR_HOST_URL` em "Settings > Secrets" no seu repositório.

---

## 🧪 Dica: Subindo o SonarQube localmente com Docker

```bash
docker run -d --name sonarqube -p 9000:9000 sonarqube:community
```

Acesse em: [http://localhost:9000](http://localhost:9000)


## 🧪 Dica: Subindo o SonarQube localmente com Docker Compose

```bash
docker compose up -d 
```

## Verificar se os Containers estão sendo executados:

```bash
✗ docker container ls

CONTAINER ID   IMAGE                           COMMAND                  CREATED              STATUS              PORTS                            NAMES
ab683a4ab637   postgres:13                     "docker-entrypoint.s…"   About a minute ago   Up About a minute   5432/tcp                         sonarqube-db-1
c96a290e7521   sonarqube:community             "/opt/sonarqube/dock…"   12 minutes ago       Up 12 minutes       0.0.0.0:9000->9000/tcp           sonarqube
```

Acesse em: [http://localhost:9000](http://localhost:9000)

Entrar com usuário e Senha:

admin
admin

sqp_72d56309221628a7fba63754d23c33eca2aeb2c5

## Instalar pysonar

```bash
sudo pip install pysonar
```

## Instalar Sonar Scanner

```bash
pysonar \
  --sonar-host-url=http://localhost:9000 \
  --sonar-token=sqp_ \
  --sonar-project-key=calculadora
```

## Instalar Sonar Scanner no Container

```bash
docker container run --rm --network=host -e SONAR_HOST_URL="http://localhost:9000/" -v ./src:/app sonarsource/sonar-scanner-cli --sonar-host-url=http://localhost:9000 --sonar-token=sqp_ --sonar-project-key=calculadora
```

---

## 🧩 Extras

* SonarQube pode ser usado em outras ferramentas de CI: **Jenkins, GitLab CI, Azure DevOps**.
* Suporta análise em pull requests.
* Você pode definir **gate de qualidade**: bloquear merge se a cobertura for baixa, por exemplo.

