import subprocess
import os

print("=" * 50)
print("🚀 启动食物推荐系统")
print("=" * 50)

# 获取项目根目录
project_root = os.path.dirname(os.path.abspath(__file__))
backend_path = os.path.join(project_root, "backend")
frontend_path = os.path.join(project_root, "frontend")

# 启动后端（FastAPI）
print("\n[1/2] 启动后端服务...")
subprocess.Popen(
    f'start cmd /k "cd /d {backend_path} && uvicorn main:app --reload --host 0.0.0.0 --port 8000"',
    shell=True
)

# 启动前端（Vite）
print("[2/2] 启动前端服务...")
subprocess.Popen(
    f'start cmd /k "cd /d {frontend_path} && npm run dev"',
    shell=True
)

print("\n" + "=" * 50)
print("✅ 启动完成！")
print("后端地址: http://localhost:8000")
print("前端地址: http://localhost:5173")
print("=" * 50)