from fastapi import APIRouter, Depends
from sqlalchemy import func, select, text
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.db.session import get_db
from app.models import Order, OrderStatus, Product

router = APIRouter(tags=["system"])


@router.get("/health")
def health(db: Session = Depends(get_db)) -> dict:
    db.execute(text("SELECT 1"))
    s = get_settings()
    return {
        "status": "ok",
        "app": s.app_name,
        "env": s.app_env,
        "database": s.database_url.split(":", 1)[0],
        "shopify_configured": s.shopify_configured,
        "ai_provider": s.ai_provider,
        "stats": {
            "products": db.scalar(select(func.count()).select_from(Product)),
            "pending_orders": db.scalar(
                select(func.count()).select_from(Order).where(Order.status == OrderStatus.PENDING)
            ),
        },
    }
