import os
import pytest
import allure
from playwright.sync_api import BrowserContext

AUTH_FILE = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'auth', 'auth.json'))

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    """自动加载固定登录态"""
    if os.path.exists(AUTH_FILE):
        return {
            **browser_context_args,
            "storage_state": AUTH_FILE,
        }
    return browser_context_args

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """失败时自动截图并附加到 Allure 报告中"""
    outcome = yield
    report = outcome.get_result()
    
    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")
        if page:
            screenshot_path = os.path.join(os.path.dirname(__file__), "..", "snapshots", "diff", f"{item.name}_failed.png")
            os.makedirs(os.path.dirname(screenshot_path), exist_ok=True)
            page.screenshot(path=screenshot_path, full_page=True)
            allure.attach.file(
                screenshot_path,
                name="Failed Screenshot",
                attachment_type=allure.attachment_type.PNG
            )
