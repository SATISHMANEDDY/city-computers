"""Run against a migrated, running local demo using Python Playwright and Chromium."""

import os
from pathlib import Path

from playwright.sync_api import expect, sync_playwright


def main():
    origin = os.environ["STOREFRONT_URL"]
    output = Path(os.environ.get("SCREENSHOT_DIR", "screenshots"))
    output.mkdir(exist_ok=True, parents=True)
    with sync_playwright() as tool:
        browser = tool.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH"))
        for name, width, height in [
            ("desktop", 1440, 900),
            ("tablet", 768, 1024),
            ("mobile", 390, 844),
        ]:
            page = browser.new_page(viewport={"width": width, "height": height})
            page.goto(origin, wait_until="networkidle")
            expect(page.get_by_role("article")).to_have_count(3)
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
            page.screenshot(path=output / f"{name}.png", full_page=True)
            page.get_by_role("searchbox").fill("B650")
            page.get_by_role("button", name="Search", exact=True).click()
            expect(page.get_by_role("article")).to_have_count(1)
            page.get_by_text("View specifications", exact=True).click()
            expect(page.get_by_role("heading", level=1)).to_have_text(
                "MSI B650 GAMING PLUS WIFI"
            )
            page.reload()
            expect(page.get_by_text("DDR5", exact=True)).to_be_visible()
            page.get_by_role("link", name="Processors", exact=True).click()
            expect(page.get_by_role("article")).to_have_count(1)
            page.get_by_role("searchbox").fill("no-matching-part")
            page.get_by_role("button", name="Search", exact=True).click()
            expect(
                page.get_by_text("No matching components.", exact=False)
            ).to_be_visible()
            page.get_by_role("link", name="Build your PC", exact=True).click()
            expect(page.locator(".part-row")).to_have_count(15)
            page.get_by_role("link", name="Select Processor", exact=True).click()
            page.get_by_role("link", name="Check AMD Ryzen 5 7600", exact=True).click()
            page.get_by_role("link", name="Select Motherboard", exact=True).click()
            page.get_by_role("link", name="Check MSI B550-A PRO", exact=True).click()
            expect(
                page.get_by_text(
                    "The processor uses AM5. The motherboard accepts AM4.", exact=True
                )
            ).to_be_visible()
            page.get_by_role("link", name="Replace Motherboard", exact=True).click()
            page.get_by_role(
                "link", name="Check MSI B650 GAMING PLUS WIFI", exact=True
            ).click()
            expect(page.get_by_text("Compatible", exact=True)).to_be_visible()
            page.reload()
            expect(page.get_by_text("2 selected", exact=True)).to_be_visible()
            page.screenshot(path=output / f"builder-{name}.png", full_page=True)
            page.get_by_role("link", name="Remove processor", exact=True).click()
            expect(page.get_by_text("1 selected", exact=True)).to_be_visible()
            page.close()
            print(
                f"Passed {name} search, detail, reload, filter, empty state and overflow"
            )
        browser.close()


if __name__ == "__main__":
    main()
