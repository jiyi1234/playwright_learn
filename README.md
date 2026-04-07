# 🎭 Playwright + Pytest + Allure 自动化测试框架

这是一个由 TRAE 智能体创建的现代化前端自动化测试仓库，实现了登录态保持、操作录制、视觉对比、以及 Allure 报告全流程自动化。

## 📁 目录结构
- `auth/`: 存储登录状态文件 `auth.json` (已被忽略，不会提交到Git)
- `scripts/`: 提供自动化执行的各类脚本（保存登录、启动录制、运行测试）
- `tests/`: 存放按模块划分的测试用例代码和 `conftest.py` (钩子函数)
- `snapshots/`: 视觉测试截图对比存放路径 (`baseline/` 与 `diff/`)
- `reports/`: Allure 测试数据和 HTML 报告存放路径

## 🚀 快速开始

### 1. 环境准备
```bash
pip install -r requirements.txt
playwright install chromium
```
*(注：如果需要查看报告，请确保系统已安装 Allure 命令行工具，如 `brew install allure`)*

### 2. 流程1：登录态固定
运行以下脚本并输入系统URL，在弹出的浏览器中完成登录并关闭，登录态即可永久保存在 `auth/auth.json`：
```bash
python scripts/save_auth.py
```

### 3. 流程2：操作录制
运行录制脚本，会自动加载 `auth.json` 跳过登录，并生成操作代码：
```bash
python scripts/start_recorder.py
```
将控制台生成的 Python 代码复制到 `tests/` 目录下的对应模块文件中。

### 4. 流程3 & 4：编写测试与基准截图预演
参考 `tests/test_template.py` 编写你的断言。由于引入了视觉对比 `expect(page).to_have_screenshot`，**首次运行**需要生成基准图：
```bash
pytest --update-snapshots
```

### 5. 流程5 & 6：截图对比日常执行与Allure报告
日常自动化运行测试（自带像素级截图对比，失败自动触发高亮差异图），并生成展示 Allure 报告：
```bash
python scripts/run_test_with_report.py
```
测试失败时会自动收集报错信息和错误现场截图，在 Allure 报告中清晰呈现。
