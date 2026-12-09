SHOP_INFO = """
query ShopInfo {
  shop {
    name
    email
    myshopifyDomain
    currencyCode
    ianaTimezone
    plan { displayName }
    primaryDomain { url }
  }
  currentAppInstallation {
    accessScopes { handle }
  }
}
"""

# Escopos que o AutoDrop OS usa ao longo das fases 2-4.
REQUIRED_SCOPES = frozenset({
    "read_products", "write_products",
    "read_inventory", "write_inventory",
    "read_locations",
    "read_orders",
    "read_merchant_managed_fulfillment_orders", "write_merchant_managed_fulfillment_orders",
})
