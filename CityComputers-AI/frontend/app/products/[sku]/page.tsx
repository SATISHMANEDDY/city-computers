import Link from "next/link";
import Image from "next/image";
import { notFound } from "next/navigation";
import { catalogueRequest, type Product } from "../../catalogue";

export default async function Details({
  params,
}: {
  params: Promise<{ sku: string }>;
}) {
  const { sku } = await params;
  let response: Response | undefined;
  try {
    response = await catalogueRequest(
      "/api/products/" + encodeURIComponent(sku),
    );
  } catch {
    return <p role="alert">Catalogue temporarily unavailable. Please retry.</p>;
  }
  if (response.status === 404) notFound();
  if (!response.ok)
    return <p role="alert">Product details temporarily unavailable.</p>;
  const p: Product = await response.json();
  return (
    <section>
      <Link href="/#catalogue">All components</Link>
      <div className="detail">
        <div>
          <p className="kicker">{p.category}</p>
          <h1>{p.name}</h1>
          <h3>Technical specifications</h3>
          <dl>
            {Object.entries(p.specifications).map(([k, v]) => (
              <div key={k}>
                <dt>{k}</dt>
                <dd>{v}</dd>
              </div>
            ))}
          </dl>
          <p>Manufacturer data reviewed {p.reviewed}.</p>
          <a className="outline" href={p.source}>
            Manufacturer specification
          </a>
        </div>
        {p.sku === "amd-ryzen-5-7600" && (
          <Image
            src="/ryzen-7600.webp"
            width={875}
            height={880}
            alt="AMD Ryzen 5 7600 processor, contact side"
          />
        )}
      </div>
    </section>
  );
}
