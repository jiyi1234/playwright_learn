import re
import allure
from playwright.sync_api import Page, expect

@allure.feature("模板模块")
@allure.story("模板功能")
@allure.title("测试用例：验证核心视觉和交互流程")
def test_module_function(page: Page):
    with allure.step("1. 访问目标页面"):
        # 1. 访问被测页面 (如果存在auth.json将自动免登录)
        page.goto("https://playwright.dev/")
        
    with allure.step("2. 执行交互操作"):
        # 2. 模拟用户操作并进行断言
        page.locator("text=Get started").click()
        expect(page).to_have_url(re.compile(r".*intro"))
        
    with allure.step("3. 视觉基准对比 (Visual Regression)"):
        # 3. 像素级截图对比
        # 首次运行请用: pytest --update-snapshots 生成基准
        # max_diff_ratio=0.01 表示允许 1% 的像素容差
        expect(page).to_have_screenshot("step3_baseline.png", max_diff_ratio=0.01)
