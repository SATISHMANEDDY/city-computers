# Verification ledger

## Catalogue read API

New files: backend/database.py, models.py, main.py, migrations/env.py, migrations/versions/001_catalogue.py, backend/tests/test_catalogue.py and test_unavailable.py, alembic.ini and requirements.lock. Initial git checkpoint contains the reference inventory.

Executed in Linux with a private temporary PostgreSQL 16.2 instance. The pgserver wheel was used only to supply test binaries. Unix socket creation failed in the sandbox. Running PostgreSQL and the tests together via loopback TCP succeeded. The database contained public manufacturer data only. No hosted service or cloud charges involved.

Alembic upgrade → schema drift check → downgrade on disposable database → upgrade passed. Pytest reported 14 passed. HTTP tests exercise a running Uvicorn application. The 503 test deliberately injects an OperationalError. Ruff caught an import ordering issue and three dictionary constructions before verification; repaired and reran. Ruff lint and format checks passed for eight files. pip check found no broken dependencies. Inputs are bounded, product search escapes SQL wildcard characters, writes are rejected and error responses exclude database details. No customer data or authentication is needed for public specifications.

Limitations: The catalogue contains three reference products. No prices, checkout, stock, images, account data or approval actions exist in this increment. Browser and Windows installation are separate checks. This is an engineering checkpoint, not a commercial release.

## Storefront catalogue

Next.js 16.5.0 production build and TypeScript checks passed. ESLint initially raised one warning on an anonymous default export in postcss.config.mjs. Replaced it with a named constant and reran lint successfully. npm audit --omit=dev returned zero reported production vulnerabilities. This scan covers the npm dependency tree only.

Visually inspected the desktop homepage in Chromium: compact utility strip, search header, dark processor spotlight and three side-by-side catalogue cards. Executed a search for B650 and opened the matching MSI record. Confirmed DDR5, socket AM5, four memory slots and the manufacturer link in the rendered detail view. Next.js used the running FastAPI service and a freshly migrated PostgreSQL database. No model-specific motherboard image with confirmed reuse rights was retrieved. No prices or inventory status are displayed. New files are under frontend/. This increment has no schema changes. Mobile and tablet visual sign-off remain outstanding.

Responsive follow-up: Playwright 1.62.0 ran frontend/tests/browser_check.py against the production Next.js build and freshly migrated FastAPI/PostgreSQL stack. The preinstalled chromium launcher lacked its executable, and Playwright CDN installation failed. The exact matching Google Chrome for Testing headless shell (151.0.7922.34) from Google's official storage endpoint worked. All three runs passed search, product detail, refresh, category filtering, empty results and horizontal overflow checks at 1440×900, 768×1024 and 390×844. Screenshots under docs/screenshots were inspected. No public deployment or external business messages.

## Builder socket validation

Added backend/builder.py, migration 002_board_socket.py, backend/tests/test_builder.py and frontend/app/builder/page.tsx. Updated the existing header, CSS and browser regression suite. MSI's B550-A PRO specification identifies AM4; this fact was added in a new migration. GET /api/builder/check resolves SKU and category from PostgreSQL. No user input supplies raw electrical specifications. Missing SKUs produce 404, invalid category or length 422. No business writes or emails exist on this path. Whole-system status deliberately remains unknown after a socket match. Private demo origin is an independently developed Aditya University student project. Owner permission for publication and third-party photo rights remain unknown.

Pytest: 22 passed against freshly migrated PostgreSQL and FastAPI, including eight builder cases. Ruff lint and format passed on 12 Python files. Production build, TypeScript and ESLint passed after moving a JSX error result outside the fetch try block. Desktop/tablet/mobile Playwright journeys cover 15 rendered rows, choose CPU, mismatched motherboard, replace motherboard, reload and remove processor. Screenshot evidence in docs/screenshots. The mobile summary appears before the selection list; the requested expandable bottom summary remains pending.
