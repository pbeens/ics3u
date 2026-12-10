"""
Make the screenshots for the home page's "What a lesson looks like" tour.

It screenshots Lesson 1 from the built site in docs/ (light mode) and saves four
JPEGs in site/images/lesson-tour/: the lesson plan, a slide with a step-through
box, the step-through box on the lesson page, and the practice page. The slide
and step-through shots have a prediction locked in and two lines run, so the
output shows the browser's answers (wasm32, Emscripten).

Render the site first, then re-render to copy the images into docs/:

    quarto render site
    python3 scripts/make_lesson_tour.py
    quarto render site

Needs Playwright with Chromium and Pillow (pip install playwright pillow;
playwright install chromium). The step-through boxes load Python (Pyodide)
from the internet, so this needs a network connection.
"""

import functools
import http.server
import io
import threading
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
OUT = ROOT / "site" / "images" / "lesson-tour"
LESSON = "modules/module-01-about-this-computer/"
SLIDE = 4  # "Predict, then run" (Reveal.js counts from 0)
PREDICTION = "CPU type: x86_64\nOperating system: Windows\nComputer name: ROOM-214-07"
WIDTH = 1200  # saved image width in pixels


def start_server():
    """
    Serve docs/ on a free local port; return the server and its base URL.
    """
    class QuietHandler(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *args):
            pass

    handler = functools.partial(QuietHandler, directory=str(DOCS))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server, f"http://127.0.0.1:{server.server_port}/"


HIDE_CSS = """
#quarto-header { display: none !important; }
a.external::after, .external-icon, a[target="_blank"]::after { display: none !important; }
"""


def hide_loading_notes(page):
    """
    Hide the navbar, external-link icons (links to the live site count as
    external when served locally), and the "Downloading Pyodide" note.
    """
    page.add_style_tag(content=HIDE_CSS)
    page.evaluate(
        """() => {
        for (const e of document.querySelectorAll('body *')) {
          if (getComputedStyle(e).position === 'fixed' && /Downloading/.test(e.textContent)
              && e.children.length < 3) e.style.display = 'none';
        }
      }"""
    )


def run_stepper(page, box, steps=3):
    """
    Type the prediction, lock it in, and press Step a few times.
    """
    box.locator("textarea.stepper-prediction").fill(PREDICTION)
    box.locator(".stepper-btn-lock").click()
    for i in range(steps):
        box.locator(".stepper-btn-primary").click()
        page.wait_for_timeout(6000 if i == 0 else 800)  # first step loads Python


def save(png, name, crop=None):
    """
    Crop a screenshot, scale it to WIDTH, and save it as a JPEG.
    """
    image = Image.open(io.BytesIO(png)).convert("RGB")
    if crop:
        image = image.crop(crop)
    height = round(image.height * WIDTH / image.width)
    image.resize((WIDTH, height), Image.Resampling.LANCZOS).save(OUT / name, quality=85)
    print(f"Wrote {OUT / name}")


def main_column(page, top, height):
    """
    Return a clip box around the page's main column, starting at top.
    """
    box = page.locator("main").first.bounding_box()
    return {"x": box["x"] - 24, "y": top, "width": box["width"] + 48, "height": height}


def main():
    """
    Take the four tour screenshots of Lesson 1.
    """
    if not (DOCS / "index.html").exists():
        raise SystemExit("docs/ not found: run `quarto render site` first.")
    OUT.mkdir(parents=True, exist_ok=True)
    server, base = start_server()
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(viewport={"width": 1280, "height": 800}, device_scale_factor=2)

            # Lesson plan: title, banners, and At a Glance.
            page.goto(base + LESSON + "lesson-01-ask-the-computer.html")
            page.wait_for_timeout(1500)
            hide_loading_notes(page)
            top = page.locator("main").first.bounding_box()["y"]
            save(page.screenshot(clip=main_column(page, max(top - 10, 0), 560)), "lesson-plan.jpg")

            # Step-through box on the lesson page.
            box = page.locator(".stepper").first
            box.scroll_into_view_if_needed()
            run_stepper(page, box)
            save(box.screenshot(), "step-through.jpg")

            # Slide with the step-through box.
            page.goto(base + LESSON + f"lesson-01-ask-the-computer-slides.html#/{SLIDE}")
            page.wait_for_timeout(2500)
            run_stepper(page, page.locator(".reveal .present .stepper").first)
            hide_loading_notes(page)
            save(page.screenshot(), "slide.jpg")

            # Practice page: the Lesson 1 section.
            page.goto(base + LESSON + "practice.html#after-lesson-1-ask-the-computer-about-itself")
            page.wait_for_timeout(2000)
            hide_loading_notes(page)
            top = page.evaluate(
                """() => {
                  const h = document.querySelector('#after-lesson-1-ask-the-computer-about-itself');
                  window.scrollTo(0, h.getBoundingClientRect().top + window.scrollY - 40);
                  return h.getBoundingClientRect().top;
                }"""
            )
            page.wait_for_timeout(300)
            save(page.screenshot(clip=main_column(page, max(top - 20, 0), 560)), "practice.jpg")

            browser.close()
    finally:
        server.shutdown()


if __name__ == "__main__":
    main()
