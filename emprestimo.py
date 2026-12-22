from dataclasses import dataclass

@dataclass
class Emprestimo:
    usuario_id: int
    livro_id: int
    dias_emprestimo: int = 0


class EmprestimoService:
    PRAZO_DIAS = 14
    MULTA_POR_DIA = 2.0

    def __init__(self, repo, email_client):
        self.repo = repo
        self.email_client = email_client

    def calcular_multa(self, dias_emprestimo: int) -> float:
        atraso = max(0, dias_emprestimo - self.PRAZO_DIAS)
        return atraso * self.MULTA_POR_DIA

    def registrar_devolucao(self, emprestimo: Emprestimo) -> float:
        multa = self.calcular_multa(emprestimo.dias_emprestimo)
        bloqueado = multa > 0

        self.repo.salvar_status(emprestimo.usuario_id, bloqueado=bloqueado, multa=multa)
        if bloqueado:
            self.email_client.enviar(emprestimo.usuario_id, f"Multa pendente: R$ {multa:.2f}")

        return multa

    def calcular_multa(self, dias_emprestimo: int) -> float:
        if dias_emprestimo < 0:
            raise ValueError("Os dias de empréstimo não podem ser negativos.")
        atraso = max(0, dias_emprestimo - self.PRAZO_DIAS)
        return atraso * self.MULTA_POR_DIA