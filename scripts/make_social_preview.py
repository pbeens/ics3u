"""
Make site/images/social-preview.png, the image shown when a link to the site
is shared (Open Graph and Twitter cards).

It screenshots the home page hero from the built site in docs/, so render the
site first:

    quarto render site
    python3 scripts/make_social_preview.py
    quarto render site   # copies the new image into docs/

Needs Playwright with Chromium (pip install playwright; playwright install chromium).
"""

from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
PAGE = ROOT / "docs" / "index.html"
OUT = ROOT / "site" / "images" / "social-preview.png"
WIDTH, HEIGHT = 1200, 630


def main():
    """
    Screenshot the top of the light-mode home page at 1200 x 630.
    """
    if not PAGE.exists():
        raise SystemExit(f"{PAGE} not found: run `quarto render site` first.")
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(
            viewport={"width": WIDTH, "height": HEIGHT},
            color_scheme="light",
        )
        page.goto(PAGE.as_uri())
        # Hide the local-file "external link" icons and let transitions finish.
        page.add_style_tag(content="a.external::after { display: none !important; }")
        page.wait_for_timeout(800)
        page.screenshot(path=str(OUT))
        browser.close()
    print(f"Wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
