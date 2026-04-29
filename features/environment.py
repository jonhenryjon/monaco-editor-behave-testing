import os
import re
import subprocess
import time
from pathlib import Path
from urllib.request import urlopen

from selenium import webdriver
from selenium.webdriver.chrome.options import Options


DEFAULT_APP_URL = "http://127.0.0.1:8080"
DEFAULT_SCREENSHOT_DIR = Path("test-artifacts/screenshots")


def _safe_filename_part(value):
    value = re.sub(r"[^A-Za-z0-9._-]+", "-", value.strip().lower())
    return value.strip("-") or "step"


def _url_is_ready(url):
    try:
        with urlopen(url, timeout=1):
            return True
    except OSError:
        return False


def _wait_for_url(url, process=None, timeout=30):
    deadline = time.time() + timeout
    while time.time() < deadline:
        if _url_is_ready(url):
            return
        if process and process.poll() is not None:
            output, _ = process.communicate(timeout=1)
            raise RuntimeError(f"Dev server exited before {url} was ready:\n{output}")
        time.sleep(0.5)
    raise RuntimeError(f"Timed out waiting for {url}")


def before_all(context):
    context.app_url = os.environ.get("APP_URL", DEFAULT_APP_URL)
    context.server_process = None
    context.screenshot_dir = Path(os.environ.get("SCREENSHOT_DIR", DEFAULT_SCREENSHOT_DIR))
    context.screenshot_dir.mkdir(parents=True, exist_ok=True)

    if "APP_URL" not in os.environ and not _url_is_ready(context.app_url):
        context.server_process = subprocess.Popen(
            ["npm", "run", "development", "--", "--host", "127.0.0.1"],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
        )
        _wait_for_url(context.app_url, process=context.server_process)

    options = Options()
    if os.environ.get("HEADLESS", "1") != "0":
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1280,900")

    context.driver = webdriver.Chrome(options=options)


def before_scenario(context, scenario):
    context.step_number = 0
    context.scenario_name = _safe_filename_part(scenario.name)


def after_step(context, step):
    driver = getattr(context, "driver", None)
    if not driver:
        return

    context.step_number += 1
    status = str(step.status).split(".")[-1]
    step_name = _safe_filename_part(f"{step.keyword}-{step.name}")
    screenshot_path = context.screenshot_dir / (
        f"{context.scenario_name}-{context.step_number:02d}-{step_name}-{status}.png"
    )
    driver.save_screenshot(str(screenshot_path))


def after_all(context):
    driver = getattr(context, "driver", None)
    if driver:
        driver.quit()

    server_process = getattr(context, "server_process", None)
    if server_process:
        server_process.terminate()
        try:
            server_process.wait(timeout=10)
        except subprocess.TimeoutExpired:
            server_process.kill()
            server_process.wait(timeout=5)
