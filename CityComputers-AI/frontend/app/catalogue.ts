export type Product = {
  sku: string;
  name: string;
  category: string;
  source: string;
  reviewed: string;
  specifications: Record<string, string | number>;
};
export async function catalogueRequest(path: string) {
  return fetch(
    new URL(path, process.env.CATALOGUE_API_ORIGIN || "http://127.0.0.1:8000"),
    { cache: "no-store", signal: AbortSignal.timeout(4500) },
  );
}
