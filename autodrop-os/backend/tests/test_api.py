from fastapi.testclient import TestClient

from app.main import app


def client():
    return TestClient(app)


def test_health_creates_db_and_reports():
    with client() as c:
        r = c.get("/api/health")
    assert r.status_code == 200
    body = r.json()
    assert body["status"] == "ok"
    assert body["database"] == "sqlite"
    assert body["shopify_configured"] is False
    assert body["stats"] == {"products": 0, "pending_orders": 0}


def test_settings_roundtrip_and_pricing_preview():
    with client() as c:
        s = c.get("/api/settings").json()
        assert s["price_ending"] in ("0.90", 0.9, "0.9")
        r = c.patch("/api/settings", json={"markup_percent": 100, "gateway_fee_percent": 5,
                                          "compare_at_percent": 0, "currency": "brl"})
        assert r.status_code == 200 and r.json()["currency"] == "BRL"
        q = c.post("/api/settings/pricing/preview", json={"cost": 20}).json()
        assert q["price"] in ("42.90", 42.9)
        bad = c.patch("/api/settings", json={"gateway_fee_percent": 150})
        assert bad.status_code == 422


def test_shopify_status_without_config_returns_400():
    with client() as c:
        r = c.get("/api/shopify/status")
    assert r.status_code == 400
    assert r.json()["detail"]["connected"] is False
