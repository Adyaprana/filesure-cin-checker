"""Optional browser integration checks. Requires Playwright + Chromium.

Run with the app at 127.0.0.1:8765; set CHROMIUM_PATH if using system Chromium.
"""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
BASE = os.environ.get("CHECKER_BASE_URL", "http://127.0.0.1:8765")
CHROMIUM = os.environ.get("CHROMIUM_PATH")
SCREENSHOTS = ROOT / "docs" / "screenshots"


def verify():
    SCREENSHOTS.mkdir(exist_ok=True)
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=CHROMIUM, args=["--no-sandbox"] if CHROMIUM else [])
        page = browser.new_page(viewport={"width": 1440, "height": 1000}, device_scale_factor=1)
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(BASE, wait_until="networkidle")
        assert page.title() == "CIN & LLPIN Checker | Identifier validation"
        page.screenshot(path=SCREENSHOTS / "desktop-empty.png", full_page=True)
        page.get_by_role("button", name="Validate identifiers").click()
        assert "at least one" in page.locator("#input-error").inner_text()
        page.get_by_role("button", name="Load example").click()
        assert page.locator("#input-count").inner_text() == "6 / 500"
        with page.expect_response(lambda r: r.url.endswith("/api/v1/validate")) as response:
            page.locator("#identifiers").press("Control+Enter")
        assert response.value.status == 200
        page.locator("#results-content").wait_for(state="visible")
        assert page.locator("#total-count").inner_text() == "6"
        assert page.locator("#valid-count").inner_text() == "4"
        assert page.locator("#invalid-count").inner_text() == "2"
        assert page.locator("#result-rows tr").count() == 6
        page.screenshot(path=SCREENSHOTS / "desktop-results.png", full_page=True)
        page.get_by_role("button", name="Invalid", exact=True).click()
        assert page.locator("#result-rows tr").count() == 2
        page.get_by_role("button", name="Companies", exact=True).click()
        assert page.locator("#result-rows tr").count() == 3
        page.get_by_role("button", name="LLPs", exact=True).click()
        assert page.locator("#result-rows tr").count() == 3
        page.get_by_role("button", name="All", exact=True).click()
        assert page.locator("#result-rows tr").count() == 6
        print("PASS desktop form, example, keyboard submission, backend fetch, summary and filters")
        for width, height in [(768, 1024), (375, 812), (320, 700)]:
            page.set_viewport_size({"width": width, "height": height})
            page.wait_for_timeout(100)
            assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth"), f"overflow at {width}px"
            if width == 375:
                page.screenshot(path=SCREENSHOTS / "mobile-results.png", full_page=True)
            print(f"PASS responsive {width}px: no document horizontal overflow")
        page.set_viewport_size({"width": 1440, "height": 1000})
        page.locator("#identifiers").fill("<img src=x onerror=alert(1)>")
        assert page.locator("#previous-results").is_visible()
        page.get_by_role("button", name="Validate identifiers").click()
        page.wait_for_function("document.getElementById('total-count').textContent === '1'")
        assert page.locator("#result-rows").inner_text().find("<IMG SRC=X ONERROR=ALERT(1)>") >= 0
        assert page.locator("#result-rows img").count() == 0
        print("PASS hostile input rendered as literal text, stale result indicator")
        page.locator("#identifiers").fill("\n".join(["AAA-1234"] * 501))
        page.get_by_role("button", name="Validate identifiers").click()
        assert "limit is 500" in page.locator("#input-error").inner_text()
        page.locator("#identifiers").fill("\n".join(["AAA-1234"] * 500))
        page.get_by_role("button", name="Validate identifiers").click()
        page.wait_for_function("document.getElementById('total-count').textContent === '500'")
        assert page.locator("#result-rows tr").count() == 50
        page.get_by_role("button", name="Next").click()
        assert page.locator("#page-label").inner_text() == "Page 2 of 10"
        print("PASS 501 limit, 500-entry batch, client pagination")
        page.route("**/api/v1/validate", lambda route: route.abort())
        page.locator("#identifiers").fill("AAA-1234")
        page.get_by_role("button", name="Validate identifiers").click()
        page.wait_for_function("document.getElementById('input-error').textContent.includes('Could not connect')")
        assert page.locator("#identifiers").input_value() == "AAA-1234"
        assert page.locator("#validate-button").is_enabled()
        page.unroute("**/api/v1/validate")
        page.route("**/api/v1/validate", lambda route: route.fulfill(status=500, content_type="application/json", body='{"detail":"error"}'))
        page.get_by_role("button", name="Validate identifiers").click()
        page.wait_for_function("document.getElementById('input-error').textContent.includes('could not process')")
        assert page.locator("#identifiers").input_value() == "AAA-1234"
        page.unroute("**/api/v1/validate")
        print("PASS network and simulated backend error: input preserved")
        page.locator("#clear-input").click()
        assert page.locator("#input-count").inner_text() == "0 / 500"
        assert not errors, errors
        print("PASS clear input and no uncaught page errors")
        browser.close()


if __name__ == "__main__":
    verify()
