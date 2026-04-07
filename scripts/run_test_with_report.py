import os
import subprocess

def main():
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    os.chdir(base_dir)
    
    print("🚀 开始执行自动化测试 (截图对比与Allure上报)...")
    test_cmd = ["pytest"]
    
    # 运行测试用例
    result = subprocess.run(test_cmd)
    
    print("\n📊 正在生成 Allure 报告...")
    report_dir = "reports/allure-report"
    # 清理并生成报告
    generate_cmd = ["allure", "generate", "reports/allure-results", "-o", report_dir, "--clean"]
    subprocess.run(generate_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    if result.returncode != 0:
        print("❌ 发现测试失败，正在自动打开 Allure 报告分析原因...")
    else:
        print("✅ 测试全部通过，打开 Allure 报告...")
        
    open_cmd = ["allure", "open", report_dir]
    subprocess.run(open_cmd)

if __name__ == "__main__":
    main()
