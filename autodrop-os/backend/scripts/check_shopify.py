"""Testa a conexão com a Shopify usando o backend/.env.

Uso (dentro de backend/):  python -m scripts.check_shopify
"""
import asyncio
import sys

from app.core.config import get_settings
from app.services.shopify import ShopifyClient, ShopifyError


async def main() -> int:
    s = get_settings()
    print(f"Loja: {s.shopify_shop_url or '(vazio)'} | API {s.shopify_api_version}")
    auth = "token fixo" if s.shopify_access_token else "client credentials"
    print(f"Autenticação: {auth}")
    try:
        async with ShopifyClient.from_settings(s) as client:
            info = await client.test_connection()
    except ShopifyError as e:
        print(f"\n[FALHOU] {type(e).__name__}: {e}")
        return 1

    print(f"\n[OK] Conectado em '{info.name}' ({info.domain})")
    print(f"     Moeda: {info.currency} | Plano: {info.plan} | Fuso: {info.timezone}")
    print(f"     Escopos: {', '.join(info.scopes) or '(nenhum)'}")
    if info.missing_scopes:
        print(f"\n[ATENÇÃO] Faltam escopos para as próximas fases: {', '.join(info.missing_scopes)}")
        return 2
    print("     Todos os escopos necessários estão liberados.")
    return 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
