from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from threading import Thread
from playwright.sync_api import sync_playwright, expect

root = Path(__file__).resolve().parents[1]
server = ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=str(root / "personal-portfolio-website")))
Thread(target=server.serve_forever, daemon=True).start()
try:
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 390, "height": 844}, color_scheme="light")
        base = f"http://127.0.0.1:{server.server_port}"
        page.goto(base + "/index.html")
        expect(page.get_by_role("heading", level=1)).to_contain_text("Siddhartha")
        page.get_by_role("button", name="Dark mode").click()
        expect(page.locator("html")).to_have_attribute("data-theme", "dark")
        page.get_by_role("link", name="Projects", exact=True).click()
        expect(page.locator("html")).to_have_attribute("data-theme", "dark")
        expect(page.locator("#project-count")).to_have_text("6 projects found")
        page.locator("#project-search").fill("MongoDB")
        expect(page.locator("#project-count")).to_have_text("1 projects found")
        expect(page.locator("#project-list > div:visible")).to_have_count(1)
        page.locator("#project-search").fill("nothing-matches")
        expect(page.locator("#project-count")).to_have_text("0 projects found")
        page.get_by_role("link", name="About", exact=True).click()
        expect(page.get_by_role("heading", level=1)).to_be_visible()
        browser.close()
        print("Portfolio navigation, theme persistence and filtering passed.")
finally:
    server.shutdown()
