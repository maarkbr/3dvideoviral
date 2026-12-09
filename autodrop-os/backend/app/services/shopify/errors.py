class ShopifyError(Exception):
    """Erro base da integração com a Shopify."""


class ShopifyConfigError(ShopifyError):
    """Credenciais ausentes ou inválidas no .env."""


class ShopifyAuthError(ShopifyError):
    """A Shopify recusou a autenticação (401/403)."""


class ShopifyAPIError(ShopifyError):
    def __init__(self, message: str, *, status_code: int | None = None, errors: list | None = None):
        super().__init__(message)
        self.status_code = status_code
        self.errors = errors or []


class ShopifyUserError(ShopifyError):
    """Mutation executada, mas a Shopify retornou userErrors (ex.: campo inválido)."""

    def __init__(self, user_errors: list[dict]):
        self.user_errors = user_errors
        msgs = "; ".join(
            f"{'.'.join(map(str, e.get('field') or []))}: {e.get('message')}" for e in user_errors
        )
        super().__init__(msgs or "userErrors")
