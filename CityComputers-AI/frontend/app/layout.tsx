import type { Metadata } from "next";
import Link from "next/link";
import "./store.css";

export const metadata: Metadata = {
  title: "City Computers | Hardware catalogue",
  description:
    "Explore processor and motherboard specifications in a private student prototype.",
};
export default function Layout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>
        <div className="utility">
          <div>
            Rajamahendravaram, Andhra Pradesh{" "}
            <span>Independent student demo</span>
          </div>
        </div>
        <header>
          <Link href="/" className="wordmark">
            <b>City</b> Computers
          </Link>
          <form action="/" role="search">
            <input
              aria-label="Search products"
              type="search"
              name="q"
              maxLength={100}
              placeholder="Search hardware by name or model"
            />
            <button>Search</button>
          </form>
        </header>
        <nav aria-label="Catalogue navigation">
          <div>
            <Link href="/builder">Build your PC</Link>
            <Link href="/">All components</Link>
            <Link href="/?category=Processor#catalogue">Processors</Link>
            <Link href="/?category=Motherboard#catalogue">Motherboards</Link>
          </div>
        </nav>
        <main>{children}</main>
        <footer>
          <div>
            <strong>City Computers</strong>
            <p>Rajamahendravaram · Student demonstration</p>
            <small>
              Ryzen 5 7600 photograph by Rainer Knäpper, resized and converted
              to WebP.{" "}
              <a href="https://artlibre.org/licence/lal/en/">
                Free Art License
              </a>{" "}
              ·{" "}
              <a href="https://commons.wikimedia.org/wiki/File:AMD_Ryzen_5_7600_bottom_IMGP6779_smial_wp.jpg">
                Original photograph
              </a>
            </small>
          </div>
        </footer>
      </body>
    </html>
  );
}
