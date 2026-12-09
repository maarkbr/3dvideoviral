from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.settings import AppSettings, ensure_settings_row
from app.schemas.settings import PriceQuoteIn, PriceQuoteOut, SettingsOut, SettingsUpdate
from app.services.pricing import PricingRules, quote

router = APIRouter(prefix="/settings", tags=["settings"])


@router.get("", response_model=SettingsOut)
def read_settings(db: Session = Depends(get_db)) -> AppSettings:
    return ensure_settings_row(db)


@router.patch("", response_model=SettingsOut)
def update_settings(payload: SettingsUpdate, db: Session = Depends(get_db)) -> AppSettings:
    row = ensure_settings_row(db)
    for key, value in payload.model_dump(exclude_unset=True, exclude_none=True).items():
        setattr(row, key, value.upper() if key == "currency" else value)
    db.commit()
    db.refresh(row)
    return row


@router.post("/pricing/preview", response_model=PriceQuoteOut)
def pricing_preview(payload: PriceQuoteIn, db: Session = Depends(get_db)) -> PriceQuoteOut:
    """Simula o preço de venda para um custo, com as regras atuais."""
    rules = PricingRules.from_settings(ensure_settings_row(db), payload.markup_percent)
    return PriceQuoteOut(**quote(payload.cost, rules).__dict__)
