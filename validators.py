import re


def normalize_and_validate_cpf(cpf: str) -> str:
    digits = re.sub(r"\D", "", cpf)
    if len(digits) != 11 or len(set(digits)) == 1:
        raise ValueError("CPF inválido")

    soma = sum(int(digits[i]) * (10 - i) for i in range(9))
    d1 = (soma * 10) % 11
    d1 = 0 if d1 == 10 else d1
    if d1 != int(digits[9]):
        raise ValueError("CPF inválido")

    soma = sum(int(digits[i]) * (11 - i) for i in range(10))
    d2 = (soma * 10) % 11
    d2 = 0 if d2 == 10 else d2
    if d2 != int(digits[10]):
        raise ValueError("CPF inválido")

    return digits


def normalize_and_validate_email(email: str) -> str:
    cleaned = email.strip().lower()
    if not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", cleaned):
        raise ValueError("Informe um e-mail válido (ex.: nome@exemplo.com).")
    return cleaned