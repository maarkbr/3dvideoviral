import os
import tempfile
from pathlib import Path

# Banco e credenciais isolados ANTES de importar o app
_tmp = Path(tempfile.mkdtemp()) / "test.db"
os.environ["DATABASE_URL"] = f"sqlite:///{_tmp}"
os.environ["SHOPIFY_SHOP_URL"] = ""
os.environ["SHOPIFY_ACCESS_TOKEN"] = ""
os.environ["SHOPIFY_CLIENT_ID"] = ""
os.environ["SHOPIFY_CLIENT_SECRET"] = ""
