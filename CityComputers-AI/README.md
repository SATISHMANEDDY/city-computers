# City Computers AI

Private student demonstration in development. The first verified business capability is a manufacturer-sourced, searchable hardware catalogue. The three catalogue entries do not establish store stock, pricing or product distribution rights.

## Windows setup

Extract this project into D:\Users\DELL\CityComputers-AI. Create a new empty local PostgreSQL database named citycomputers using an account you control. The account applying migrations needs schema creation privileges. For a shared deployment use a separate least-privilege runtime account.

```powershell
Set-Location 'D:\Users\DELL\CityComputers-AI'
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.lock
$databaseSecret = Read-Host 'Local PostgreSQL SQLAlchemy URL' -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $databaseSecret).Password
.\.venv\Scripts\python.exe -m alembic upgrade head
.\.venv\Scripts\python.exe -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
```

Use a URL of the form `postgresql+psycopg://user:encoded-password@localhost:5432/citycomputers`.

Open http://localhost:8000/docs for the interactive API. GET /api/products accepts q, category, limit (1–100) and offset (zero or greater). GET /api/products/{sku} returns a single record or 404. Invalid queries return 422 and connectivity failures return 503. Both routes are public read-only operations.

## Tests

Use a fresh migrated development database for the tests. With the server running, open another PowerShell in the project directory.

```powershell
$env:TEST_API_URL = 'http://127.0.0.1:8000'
.\.venv\Scripts\python.exe -m pytest -q backend/tests
.\.venv\Scripts\ruff.exe check backend
.\.venv\Scripts\ruff.exe format --check backend
```

## Understanding the first increment

FastAPI validates query parameters in backend/main.py. SQLAlchemy builds parameterized SELECT statements. The session ends after each request. Pydantic limits serialized fields to the public ProductView. Product source and review date accompany every specification. Schema changes belong in new Alembic revisions; do not edit a migration after it has shipped. To add a filter, introduce an optional bounded query field, add its predicate to the same select, then test valid, absent and invalid values.

Demo questions: What happens when a customer searches for a literal percent sign? Why can a manufacturer source establish a core count but not local stock? Show the same SKU after a restart. Where would a future stock check belong before order confirmation?

Read docs/research.md, docs/assets.csv and docs/requirements.csv for research evidence, rights and initial scope. See docs/verification.md for tested milestones.

## Run the storefront

Keep the API terminal open. In a second PowerShell window run:

```powershell
Set-Location 'D:\Users\DELL\CityComputers-AI\frontend'
npm ci
npm run build
npm start
```

Open http://localhost:3000. Search B650 and open **View specifications**. The Next.js server fetches FastAPI on localhost port 8000; set CATALOGUE_API_ORIGIN if you use another address. Change the store layout in frontend/app/layout.tsx, catalogue presentation in page.tsx and details in products/[sku]/page.tsx. Catalogue search state lives in the URL. This preserves filtered links after refresh. The photograph is licensed separately as documented in docs/assets.csv.

## Browser regression check

The Python browser suite requires Playwright 1.62.0 and its matching Chromium binary. With both application servers running:

```powershell
Set-Location 'D:\Users\DELL\CityComputers-AI'
.\.venv\Scripts\python.exe -m pip install playwright==1.62.0
.\.venv\Scripts\python.exe -m playwright install chromium
$env:STOREFRONT_URL='http://127.0.0.1:3000'
$env:SCREENSHOT_DIR='docs/screenshots'
.\.venv\Scripts\python.exe frontend/tests/browser_check.py
```

## Demonstrate the first compatibility rule

Open **Build your PC**, select **AMD Ryzen 5 7600**, then check **MSI B550-A PRO**. Explain why the CPU socket is incompatible. Replace the board with **MSI B650 GAMING PLUS WIFI**. The socket result changes to Compatible while the complete assembly still has insufficient verified data. Reload or copy the browser URL to restore the selection. It contains catalogue SKUs only.

FastAPI exposes GET /api/builder/check with optional cpu and board SKU strings. The server looks up both rows and validates their categories. The Python rule compares verified sockets, and a missing specification produces an unknown result. API consumers cannot supply their own socket values. No side effects require authorization. Add future checks in backend/builder.py with a manufacturer source, a known match, a mismatch and a missing-data test. Demo question: Why would a matching AM5 socket still be insufficient to promise that the machine will boot?

The 15 category rows establish the intended layout. Processor and motherboard are the only populated categories in this checkpoint. Prices, BIOS qualification, power estimates, durable build accounts, carts, PDF quotations and LangGraph are pending.
