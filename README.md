# MedComunia

Projeto académico de engenharia de qualidade e testes de software para um sistema de gestão bibliotecária (controlo de acervo, empréstimos, devoluções, renovação de obras, bloqueio cadastral, cálculo de multas de **R$ 2,00/dia** e evolução com reserva prévia via WhatsApp)[cite: 1].

## Estrutura do repositório
- `emprestimo.py`: modelo `Emprestimo` e regra de negócio em `EmprestimoService` (prazo de 14 dias, multa diária e bloqueio/notificação).
- `test_emprestimo.py`: testes unitários com `pytest`, análise de valores de fronteira (13, 14, 15 e 22 dias) e *mocks*[cite: 1].
- `.gitignore`: exclusão de artefactos locais (`__pycache__/`, `*.pyc`, `.pytest_cache/`).

## Como executar os testes
```bash
pytest -v
