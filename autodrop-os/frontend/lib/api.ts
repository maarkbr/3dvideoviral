export const API_URL = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";

export type Health = {
  status: string;
  app: string;
  database: string;
  shopify_configured: boolean;
  ai_provider: string;
  stats: { products: number; pending_orders: number };
};

export type ShopifyStatus =
  | {
      connected: true;
      api_version: string;
      shop: { name: string; domain: string; currency: string; plan: string | null };
      missing_scopes: string[];
      ready: boolean;
    }
  | { connected: false; error: string };

export async function apiGet<T>(path: string): Promise<{ ok: boolean; data?: T; error?: string }> {
  try {
    const res = await fetch(`${API_URL}${path}`, { cache: "no-store" });
    const body = await res.json();
    if (!res.ok) return { ok: false, data: body.detail as T, error: body.detail?.error ?? res.statusText };
    return { ok: true, data: body as T };
  } catch {
    return { ok: false, error: `Backend fora do ar em ${API_URL}` };
  }
}
