import os
import subprocess

AUTH_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'auth'))
AUTH_FILE = os.path.join(AUTH_DIR, 'auth.json')

def main():
    url = input("请输入需要录制测试用例的系统URL: ")
    
    cmd = ["playwright", "codegen"]
    
    if os.path.exists(AUTH_FILE):
        print(f"\n🔓 检测到登录态文件 {AUTH_FILE}，将自动加载跳过登录。")
        cmd.extend(["--load-storage", AUTH_FILE])
    else:
        print("\n⚠️ 未检测到登录态文件，将以无登录态模式启动。建议先运行 save_auth.py。")
        
    cmd.append(url)
    
    print("🎥 正在启动录制器... 请在浏览器中执行测试操作，生成的代码会自动在控制台输出。")
    subprocess.run(cmd)

if __name__ == "__main__":
    main()
