# City Computers AI · Reference and business review

Independent prototype for a proposed owner demonstration. Research reviewed on 3 December 2026 (India). Deployment rights and business authorization are pending.

## Business identity

The supplied exterior has CITY COMPUTERS and AMD signage. The number on the overlay matches one number supplied in the brief. The logo contains a different landline. Neither image verifies contact ownership or current hours. Wheree and Bharatibiz list 8-24-163/2 Main Road, Innespeta. Justdial search results list 33-3-17/1 near Big Mosque, T Nagar. These may represent different premises. Keep both out of transactional messages until the owner identifies the correct address. The laptop counter shows ASUS branding but no store-specific identifier. Research does not establish retailer affiliation, stock, opening hours, warranty terms, financing or repair capability.

Secondary sources: https://www.wheree.com/Shopping-c72-g3394515-rajahmundry and https://www.bharatibiz.com/en/city-computers_18a-099491-64777 and https://www.justdial.com/jdmart/Rajahmundry/14-Series-Laptops/jdm-1148133-ent-5-24483590/suppliers

The supplied Google knowledge link, Instagram profile/reel, Rajahmundry100 and Hidoot detail pages and direct Justdial listing did not yield usable business evidence. Justdial products and four Google-hosted image links were not independently verified. No owner interview, permission document, TechGear source repository or separate MDComputers screenshot set was available among the mounted files.

## Recording and page inventory

The H.264 recording is 1920 × 1080, approximately 174 seconds including browser chrome. Desktop samples every five seconds. Dimensions below are visual proportions, not measured CSS values. The supplied recording takes precedence over changed live content.

| Approximate seconds | Surface | Observed behaviour and design |
|---|---|---|
| 0–5 | Laptop listing | Compact white two-tier header, category trigger and centered search. Filter sidebar beside cards in a three-column results grid. Product images on white, small metadata, strong price and outline action. |
| 5–20 | Product detail | Large left gallery, thumbnails beneath. Right title, current price, delivery check, red purchase action beside black secondary action. Specifications further down with labels in left column and rectangular advertising to the right. |
| 25–45 | Retail navigation | Category image tiles in an overlay above a promotional hero. Secondary store menu with grouped location links. Hover/keyboard trigger timing cannot be established from sampled frames alone. |
| 50–60 | Builder | Light neutral background. Wider white selection panel and narrower white summary. Required parts listed before any selection. |
| 60–110 | Component discovery | Category rows expand in place; three product cards per row with image, price and red add button. Select filters and sorting above cards. Summary remains visible while the left pane scrolls. |
| 110–125 | Peripherals and footer | Peripherals appear below core parts. Dark full-width footer with compact link columns. |
| 125–140 | Sign-in | Centred two-panel login dialog and dimmed background. Recording does not establish session security or successful login. |
| 140–174 | Detail, listing and search | Large cabinet image, laptop results, desktop search suggestions and accessory grids. Thin dividers and long white product lists. |

Live homepage text confirms search, customer access, comparison, wishlist and cart drawer. Legacy builder describes saved/printed/shared configurations and a line-item table. Newer builder lists missing essentials and compatible-part filtering. Links: https://mdcomputers.in/ · https://mdcomputers.in/build_your_pc/build_your_pc.php · https://mdcomputers.in/build_your_pc/build_your_pc/

Checkout, account history, builder persistence, all combinations of components, carousel timing, mobile layouts and exact fonts were not verified in the recording. Proposed mobile design uses a compact search bar and expandable bottom summary. Provisional tokens from brief: white, #171717, #F5F5F5, #E5E5E5, #E60012, green reserved for verified stock/savings. Do not reproduce any competitor banner.

## Hardware imagery

The recording shows a ProArt laptop family, HAF case imagery, cooler boxes, board photos, black power supplies, mice, keyboards and monitor fronts. Family recognition is insufficient for exact SKU matching. No product photo has established rights for redistribution. Use the per-asset register before ingesting an exact manufacturer part, dimensions, image view, attribution, terms and local file hash. No third-party artwork is bundled.

## Architecture and delivery sequence

Next.js/React/TypeScript frontend → FastAPI modular monolith → PostgreSQL. All commercial writes run through the same domain services as agent tools. Separate public catalogue reads from authenticated customer records and role-restricted operations. Alembic versions track schema state. A LangGraph supervisor will call specialist tools only once their backing operations pass integration tests. A persistence checkpoint is not business authorization. Owner decisions need scoped roles, idempotency and a transactional audit trail.

| Phase | Gate before advancing |
|---|---|
| 1 Foundation | Install reproducibly, migrate an empty PostgreSQL DB, exercise first read endpoint, error paths, rollback, quality tools and Git review. |
| 2 Storefront | Verify rendered retail shell, working discovery controls, keyboard navigation and desktop/tablet/mobile layouts. |
| 3 Catalogue | Verify provenance, import/export, search/filter/sort, details, compare and wishlist. |
| 4 Builder | Exercise all 15 categories, quantities, replacements, unknown specs, physical/electrical constraints, persistence, PDF and restore. |
| 5 Commerce | Validate server prices, stock, transactional ordering, isolated customer histories, simulated checkout. |
| 6 Agents | Test supervisor, one tool per specialist increment, memory, denial cases and confirmation boundaries. |
| 7 Service | Follow a ticket from intake through estimate, customer approval and collection. |
| 8 B2B | Trace corporate enquiry to revisioned itemized quote and owner approval; label illustrative EMI. |
| 9 Owner | Verify each role, audit trail, notifications, inventory and analytics with actual database records. |
| 10 QA | Re-run earlier suites plus accessibility, responsive UI, performance and security checks. |
| 11 Deployment | Validate Docker and CI, recovery, AWS estimates and least privilege before paid deployment. |
| 12 Demonstration | Rehearse eight scenarios and document evidence and pilot limitations. |

## Developer environment

Test host is Linux, Python 3.12.16, Node 24.22.3, Git 2.56.1. Chromium, FFmpeg, Python Playwright, FastAPI and Uvicorn present. No preexisting project checkout, postgres executable, Docker CLI or Ruff on the original PATH. Windows D-drive setup remains a separate environment. No remote push or paid deployment is authorized.
