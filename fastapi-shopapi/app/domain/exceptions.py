"""Excepciones de dominio."""


class DomainError(Exception):
    """Excepcion base de dominio."""


class NotFoundError(DomainError):
    def __init__(self, message: str = "Not found.") -> None:
        self.message = message
        super().__init__(message)


class UnauthorizedError(DomainError):
    def __init__(self, message: str = "Could not validate credentials.") -> None:
        self.message = message
        super().__init__(message)


class PermissionDeniedError(DomainError):
    def __init__(
        self,
        message: str = "You do not have permission to perform this action.",
    ) -> None:
        self.message = message
        super().__init__(message)


class PlainDetailError(DomainError):
    """Error de negocio expuesto como HTTPException(detail=...)."""

    def __init__(self, message: str, status_code: int = 400) -> None:
        self.message = message
        self.status_code = status_code
        super().__init__(message)


class FieldValidationError(DomainError):
    """Errores de validacion por campo: {"campo": ["mensaje"]}."""

    def __init__(self, errors: dict[str, list[str]]) -> None:
        self.errors = errors
        super().__init__(str(errors))


class SimpleError(DomainError):
    """Error de negocio expuesto como {"error": "mensaje"}."""

    def __init__(self, message: str) -> None:
        self.message = message
        super().__init__(message)


class InvalidTokenError(DomainError):
    """Un token JWT no se pudo decodificar o no tiene el tipo esperado."""

    def __init__(
        self,
        message: str = "Token is invalid or expired.",
    ) -> None:
        self.message = message
        super().__init__(message)
