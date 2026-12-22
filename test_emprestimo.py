import pytest
from unittest.mock import MagicMock
from emprestimo import Emprestimo, EmprestimoService


# Valores de Fronteira e Classes de Equivalência (13, 14, 15 e 22 dias)
@pytest.mark.parametrize("dias, multa_esperada", [
    (13, 0.0),   # Dentro do prazo (N-1)
    (14, 0.0),   # Limite do prazo (N)
    (15, 2.0),   # Atraso inicial (N+1)
    (22, 16.0),  # Atraso prolongado (+8 dias)
])
def test_calcular_multa_fronteiras(dias, multa_esperada):
    service = EmprestimoService(repo=MagicMock(), email_client=MagicMock())
    assert service.calcular_multa(dias) == multa_esperada


# Teste com Dublês (Mocks) isolando banco e e-mail
def test_devolucao_com_atraso_bloqueia_e_notifica():
    repo_mock = MagicMock()
    email_mock = MagicMock()
    service = EmprestimoService(repo=repo_mock, email_client=email_mock)

    multa = service.registrar_devolucao(Emprestimo(usuario_id=1, livro_id=10, dias_emprestimo=15))

    assert multa == 2.0
    repo_mock.salvar_status.assert_called_once_with(1, bloqueado=True, multa=2.0)
    email_mock.enviar.assert_called_once()

def test_calcular_multa_dias_negativos_lanca_erro():
    service = EmprestimoService(repo=MagicMock(), email_client=MagicMock())
    with pytest.raises(ValueError, match="não podem ser negativos"):
        service.calcular_multa(-1)


def test_devolucao_no_prazo_nao_bloqueia_nem_notifica():
    repo_mock = MagicMock()
    email_mock = MagicMock()
    service = EmprestimoService(repo=repo_mock, email_client=email_mock)

    multa = service.registrar_devolucao(Emprestimo(usuario_id=1, livro_id=10, dias_emprestimo=14))

    assert multa == 0.0
    repo_mock.salvar_status.assert_called_once_with(1, bloqueado=False, multa=0.0)
    email_mock.enviar.assert_not_called()