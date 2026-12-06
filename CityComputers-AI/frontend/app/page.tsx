import Link from "next/link";
import Image from "next/image";
import { catalogueRequest, type Product } from "./catalogue";

export const dynamic = "force-dynamic";
export default async function Store({
  searchParams,
}: {
  searchParams: Promise<{ q?: string; category?: string }>;
}) {
  const params = await searchParams;
  const q = typeof params.q === "string" ? params.q.trim() : "";
  const category = typeof params.category === "string" ? params.category : "";
  let products: Product[] = [];
  let error = "";
  try {
    const response = await catalogueRequest(
      "/api/products?" + new URLSearchParams({ q, category }),
    );
    if (response.ok) products = await response.json();
    else
      error =
        response.status === 422
          ? "Search must be 100 characters or fewer."
          : "Catalogue temporarily unavailable. Please try again.";
  } catch {
    error = "The catalogue service is unavailable. Please try again.";
  }
  return (
    <>
      {!q && !category && (
        <section className="hero">
          <div>
            <p className="kicker">PROCESSOR SPOTLIGHT</p>
            <h1>
              AMD Ryzen<span>5 7600</span>
            </h1>
            <p>
              6 cores <i /> 12 threads <i /> AM5 socket
            </p>
            <Link className="action" href="/products/amd-ryzen-5-7600">
              Explore processor
            </Link>
          </div>
          <Image
            src="/ryzen-7600.webp"
            alt="Gold contacts on the underside of the AMD Ryzen 5 7600"
            width={875}
            height={880}
            priority
          />
        </section>
      )}
      <section id="catalogue">
        <p className="kicker">COMPONENT CATALOGUE</p>
        <h2>
          {q ? "Results for “" + q + "”" : category || "Explore hardware"}
        </h2>
        <div className="catalogue-grid">
          <aside>
            <h3>Category</h3>
            {["All components", "Processor", "Motherboard"].map((c) => (
              <Link
                key={c}
                aria-current={
                  (!category && c === "All components") || category === c
                    ? "page"
                    : undefined
                }
                href={{
                  pathname: "/",
                  query: {
                    ...(q ? { q } : {}),
                    ...(c === "All components" ? {} : { category: c }),
                  },
                  hash: "catalogue",
                }}
              >
                {c}
              </Link>
            ))}
          </aside>
          <div className="results">
            {error ? (
              <p role="alert">{error}</p>
            ) : products.length === 0 ? (
              <p>
                No matching components. <Link href="/">Clear filters</Link>
              </p>
            ) : (
              products.map((p) => (
                <article key={p.sku}>
                  <p className="kicker">{p.category}</p>
                  <h3>
                    <Link href={"/products/" + p.sku}>{p.name}</Link>
                  </h3>
                  <dl>
                    {Object.entries(p.specifications)
                      .slice(0, 3)
                      .map(([k, v]) => (
                        <div key={k}>
                          <dt>{k}</dt>
                          <dd>{v}</dd>
                        </div>
                      ))}
                  </dl>
                  <Link className="outline" href={"/products/" + p.sku}>
                    View specifications
                  </Link>
                </article>
              ))
            )}
          </div>
        </div>
      </section>
    </>
  );
}
