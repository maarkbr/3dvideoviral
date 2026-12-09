from fastapi import APIRouter, HTTPException

from app.core.config import get_settings
from app.services.shopify import (
    ShopifyAPIError, ShopifyAuthError, ShopifyClient, ShopifyConfigError,
)

router = APIRouter(prefix="/shopify", tags=["shopify"])


@router.get("/status")
async def shopify_status() -> dict:
    """Testa a autenticação e devolve dados da loja + escopos faltantes."""
    settings = get_settings()
    try:
        async with ShopifyClient.from_settings(settings) as client:
            info = await client.test_connection()
    except ShopifyConfigError as e:
        raise HTTPException(status_code=400, detail={"connected": False, "error": str(e)})
    except ShopifyAuthError as e:
        raise HTTPException(status_code=401, detail={"connected": False, "error": str(e)})
    except ShopifyAPIError as e:
        raise HTTPException(status_code=502, detail={"connected": False, "error": str(e)})

    return {
        "connected": True,
        "api_version": settings.shopify_api_version,
        "shop": {
            "name": info.name,
            "domain": info.domain,
            "email": info.email,
            "currency": info.currency,
            "timezone": info.timezone,
            "plan": info.plan,
            "primary_url": info.primary_url,
        },
        "scopes": info.scopes,
        "missing_scopes": info.missing_scopes,
        "ready": not info.missing_scopes,
    }
