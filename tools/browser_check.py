"""Optional smoke test in Chromium with synthetic audio and no physical microphone."""

import shutil
import tempfile
from pathlib import Path

from playwright.sync_api import sync_playwright

from .check_recording import check
from .recorder import build


def run():
    with tempfile.TemporaryDirectory() as temp, sync_playwright() as playwright:
        page_path = Path(temp) / "recorder.html"
        page_path.write_text(build(), encoding="utf-8")
        browser = playwright.chromium.launch(
            executable_path=shutil.which("chromium"),
            args=[
                "--use-fake-device-for-media-stream",
                "--use-fake-ui-for-media-stream",
            ],
        )
        page = browser.new_page()
        errors = []
        requests = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.on(
            "request",
            lambda r: requests.append(r.url) if r.url.startswith("http") else None,
        )
        page.goto(page_path.as_uri())
        assert page.locator("option").count() == 6
        page.select_option("#study", "baltimore")
        page.click("button[type=submit]")
        for _ in range(2):
            page.click("#record")
            page.wait_for_selector("#record.recording")
            page.wait_for_timeout(800)
            page.click("#record")
            page.wait_for_selector("#keep:visible")
            page.locator("audio").evaluate("(audio)=>audio.play()")
        page.click("#keep")
        page.click("#skip")
        page.set_viewport_size({"width": 390, "height": 800})
        assert page.evaluate("document.body.scrollWidth<=innerWidth")
        with page.expect_download() as download:
            page.click("#save")
        archive = Path(temp) / "takes.zip"
        download.value.save_as(archive)
        report = check(archive)
        assert report["kept"] == 1 and report["remaining"] == 39
        assert report["study"] == "baltimore"
        page.click("#reset")
        page.select_option("#study", "boston")
        page.click("button[type=submit]")
        page.evaluate(
            "Object.defineProperty(navigator.mediaDevices,'getUserMedia',{value:()=>Promise.reject(new Error('Denied'))})"
        )
        page.click("#record")
        page.wait_for_selector("#notice:visible")
        assert page.locator("#record").is_enabled()
        assert not errors and not requests, (errors, requests)
        browser.close()
        print(
            "Recorder capture, playback, retake, export and permission handling passed."
        )


if __name__ == "__main__":
    run()
