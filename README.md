# MedComunia

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)
![Pytest](https://img.shields.io/badge/Tests-pytest-0A9EDC?logo=pytest&logoColor=white)
![Status](https://img.shields.io/badge/Status-Em%20desenvolvimento-yellow)

Projeto acadêmico de **engenharia de qualidade e testes de software** para um sistema de gestão bibliotecária. O foco é aplicar boas práticas de design orientado a serviços, validação de regras de negócio e testes unitários automatizados com análise de valores de fronteira e dublês de teste (*mocks*).

## 📋 Escopo do Sistema
- Controle de acervo, empréstimos e devoluções
- Cálculo automático de multas por atraso (**R$ 2,00/dia**)
- Bloqueio cadastral e notificação de pendências ao usuário
- Renovação de obras *(em planejamento)*
- Reserva prévia via WhatsApp *(em planejamento)*

## 📂 Estrutura do Repositório

```text
medcomunia/
├── emprestimo.py        # Modelo Emprestimo e regras de negócio em EmprestimoService
├── test_emprestimo.py   # Testes unitários com pytest, valores de fronteira e mocks
├── .gitignore           # Exclusão de artefatos locais (__pycache__/, *.pyc, .pytest_cache/)
└── README.md            # Documentação do projeto
```

## ⚙️ Regras de Negócio (`EmprestimoService`)

| Regra | Comportamento |
| :--- | :--- |
| **Prazo padrão** | `14` dias corridos (`PRAZO_DIAS = 14`). |
| **Valor da multa** | `R$ 2,00` por dia de atraso (`MULTA_POR_DIA = 2.0`). |
| **Validação de entrada** | Valores negativos para `dias_emprestimo` lançam `ValueError`. |
| **Devolução com atraso** | Atualiza o status do usuário como bloqueado (`bloqueado=True`), registra a multa no repositório e dispara e-mail de notificação. |
| **Devolução no prazo** | Atualiza o status do usuário como liberado (`bloqueado=False`), registra multa `0.0` e **não** envia e-mail. |

## 🚀 Como Começar

### Pré-requisitos
- [Python 3.8+](https://www.python.org/downloads/)
- [Git](https://git-scm.com/)
- `pytest`

### 1. Clonar o repositório
```bash
git clone https://github.com/mirian-bot/medcomunia.git
cd medcomunia
```

### 2. Criar e ativar um ambiente virtual (opcional, mas recomendado)
```bash
python -m venv .venv
```
- **Linux/macOS:**
  ```bash
  source .venv/bin/activate
  ```
- **Windows (PowerShell):**
  ```powershell
  .venv\Scripts\Activate.ps1
  ```

### 3. Instalar o `pytest`
```bash
pip install pytest
```

## 🧪 Executando os Testes

Para rodar a suíte completa de testes com saída detalhada:
```bash
pytest -v
```

### Estratégias de Teste Aplicadas
1. **Análise de Valores de Fronteira e Classes de Equivalência (`test_calcular_multa_fronteiras`):**
   - `13` dias ($N - 1$): dentro do prazo $\rightarrow$ `R$ 0,00`
   - `14` dias ($N$): limite exato do prazo $\rightarrow$ `R$ 0,00`
   - `15` dias ($N + 1$): início do atraso $\rightarrow$ `R$ 2,00`
   - `22` dias ($N + 8$): atraso prolongado $\rightarrow$ `R$ 16,00`
2. **Teste de Entrada Inválida (`test_calcular_multa_dias_negativos_lanca_erro`):**
   - Garante que valores negativos (`-1`) disparam `ValueError`.
3. **Testes com Dublês / Mocks (`unittest.mock.MagicMock`):**
   - Isolam o banco de dados (`repo`) e o serviço de e-mail (`email_client`).
   - Validam devolução **com atraso** (`bloqueado=True`, envio de notificação) e devolução **no prazo** (`bloqueado=False`, sem envio de e-mail).
