import os
import subprocess

AUTH_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'auth'))
AUTH_FILE = os.path.join(AUTH_DIR, 'auth.json')

def main():
    os.makedirs(AUTH_DIR, exist_ok=True)
    url = input("请输入需要录制登录态的系统URL: ")
    print(f"\n🚀 正在启动浏览器录制登录态，请在浏览器中完成登录操作...\n✅ 登录完成后直接关闭浏览器窗口即可。")
    
    cmd = [
        "playwright", "codegen",
        "--save-storage", AUTH_FILE,
        url
    ]
    subprocess.run(cmd)
    print(f"\n🎉 登录态已成功保存至: {AUTH_FILE}")

if __name__ == "__main__":
    main()
