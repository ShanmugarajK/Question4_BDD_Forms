import logging
import re
from datetime import datetime
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from utils.config import BASE_URL, HEADLESS, PAGE_LOAD_TIMEOUT, SCREENSHOTS_DIR, WINDOW_SIZE

def before_all(context):
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s - %(message)s",
        handlers=[logging.FileHandler("behave.log", encoding="utf-8"), logging.StreamHandler()],
    )
    options = Options()
    if HEADLESS:
        options.add_argument("--headless=new")
    options.add_argument(f"--window-size={WINDOW_SIZE}")
    context.driver = webdriver.Chrome(options=options)
    context.driver.set_page_load_timeout(PAGE_LOAD_TIMEOUT)
    context.base_url = BASE_URL
    logging.info("WebDriver started")

def after_step(context, step):
    if str(step.status).lower() not in {"failed", "error"}:
        return
    driver = getattr(context, "driver", None)
    if driver is None:
        return
    safe = lambda value: re.sub(r"[^A-Za-z0-9_-]+", "_", value).strip("_") or "unnamed"
    scenario = getattr(context, "scenario", None)
    feature = getattr(getattr(scenario, "feature", None), "name", "feature")
    scenario_name = getattr(scenario, "name", "scenario")
    SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)
    filename = "__".join([
        safe(feature), safe(scenario_name), safe(step.name),
        datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    ]) + ".png"
    path = SCREENSHOTS_DIR / filename
    try:
        if driver.save_screenshot(str(path)):
            logging.error("Failure screenshot saved: %s", path)
        else:
            logging.error("WebDriver could not save failure screenshot: %s", path)
    except Exception:
        logging.exception("Unable to capture failure screenshot")

def after_all(context):
    driver = getattr(context, "driver", None)
    if driver is not None:
        driver.quit()
        logging.info("WebDriver closed")
