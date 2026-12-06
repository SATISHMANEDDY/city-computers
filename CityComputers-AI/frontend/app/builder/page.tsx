import Link from "next/link";
import { catalogueRequest, type Product } from "../catalogue";

type Check = {
  categories: string[];
  socket_status: string;
  overall_status: string;
  explanation: string;
};
type Params = { cpu?: string; board?: string; step?: string };
export default async function Builder({
  searchParams,
}: {
  searchParams: Promise<Params>;
}) {
  const raw = await searchParams;
  const cpu = typeof raw.cpu === "string" ? raw.cpu : "",
    board = typeof raw.board === "string" ? raw.board : "";
  const step = typeof raw.step === "string" ? raw.step : "";
  let check: Check, products: Product[];
  try {
    const [checks, items] = await Promise.all([
      catalogueRequest(
        "/api/builder/check?" + new URLSearchParams({ cpu, board }),
      ),
      catalogueRequest("/api/products?limit=100"),
    ]);
    if (!checks.ok || !items.ok) throw new Error("Build data unavailable");
    [check, products] = await Promise.all([checks.json(), items.json()]);
  } catch {
    return (
      <section role="alert">
        <h1>Build unavailable</h1>
        <p>Check your selection or try again later.</p>
        <Link href="/builder">Start a fresh configuration</Link>
      </section>
    );
  }
  function href(changes: Params) {
    return { pathname: "/builder", query: { cpu, board, step, ...changes } };
  }
  const selected = products.filter((p) => p.sku === cpu || p.sku === board);
  return (
    <section>
      <p className="kicker">PC CONFIGURATOR</p>
      <h1 className="builder-title">Build your PC</h1>
      <div className="builder-grid">
        <div className="parts">
          {check.categories.map((c) => {
            const options = products.filter((p) => p.category === c);
            const choice = selected.find((p) => p.category === c);
            return (
              <div className="part" key={c}>
                <div className="part-row">
                  <div>
                    <strong>{c}</strong>
                    <p>
                      {choice?.name ||
                        (!options.length
                          ? "No verified entries yet"
                          : "Choose a component")}
                    </p>
                  </div>
                  {!!options.length && (
                    <Link
                      className="outline"
                      href={href({ step: step === c ? "" : c })}
                    >
                      {step === c ? "Close" : choice ? "Replace" : "Select"}
                      <span className="sr-only"> {c}</span>
                    </Link>
                  )}
                </div>
                {step === c && (
                  <div className="pick">
                    {options.map((p) => (
                      <div key={p.sku}>
                        <strong>{p.name}</strong>
                        <p>{Object.values(p.specifications).join(" · ")}</p>
                        <Link
                          className="outline"
                          href={href({
                            [c === "Processor" ? "cpu" : "board"]: p.sku,
                            step: "",
                          })}
                        >
                          Check {p.name}
                        </Link>
                      </div>
                    ))}
                  </div>
                )}
              </div>
            );
          })}
        </div>
        <aside className="summary">
          <h2>Your build</h2>
          <p>{selected.length} selected</p>
          {selected.map((p) => (
            <div className="chosen" key={p.sku}>
              <b>{p.name}</b>
              <Link
                href={href({
                  [p.category === "Processor" ? "cpu" : "board"]: "",
                })}
              >
                Remove {p.category.toLowerCase()}
              </Link>
            </div>
          ))}
          <hr />
          <h3>Socket check</h3>
          <p>{check.socket_status}</p>
          <p>{check.explanation}</p>
          <h3>Overall compatibility</h3>
          <b>{check.overall_status}</b>
        </aside>
      </div>
    </section>
  );
}
