
# 美食推荐系统 README.md

```markdown
# 🍜 美食推荐系统

一个基于 FastAPI + React 的现代化美食推荐平台，提供美食浏览、分类筛选、搜索和收藏等功能。

## 📋 项目简介

本项目是一个全栈美食推荐系统，用户可以：
- 浏览各类美食信息
- 按分类筛选美食
- 搜索心仪的美食
- 收藏喜欢的美食
- 查看美食详情、价格和评分

## 🛠️ 技术栈

### 前端
- **框架**: React 18
- **构建工具**: Vite
- **UI 组件**: Ant Design
- **图标**: @ant-design/icons
- **HTTP 客户端**: Axios

### 后端
- **框架**: FastAPI
- **数据库**: SQLite / MySQL
- **API 文档**: Swagger UI (自动生成)

## ✨ 功能特性

- ✅ 美食列表展示（卡片式布局）
- ✅ 分类筛选功能
- ✅ 实时搜索
- ✅ 收藏/取消收藏
- ✅ 用户认证系统
- ✅ 响应式设计

## 📁 项目结构

```
Food_recommand_system/
├── frontend/              # 前端项目
│   ├── src/
│   │   ├── pages/        # 页面组件
│   │   ├── components/   # 公共组件
│   │   └── App.jsx       # 根组件
│   ├── package.json
│   └── vite.config.js
│
└── backend/              # 后端项目
    ├── main.py           # 主应用入口
    ├── models.py         # 数据模型
    ├── database.py       # 数据库配置
    └── requirements.txt  # Python 依赖
```

## 🚀 快速开始

### 前置要求

- Node.js 16+ 
- Python 3.8+
- npm 或 yarn

### 1. 克隆项目

```bash
git clone <your-repo-url>
cd Food_recommand_system
```

### 2. 安装依赖

#### 前端依赖

```bash
cd frontend
npm install
```

#### 后端依赖

```bash
cd ../backend
pip install -r requirements.txt
```

### 3. 运行项目

#### 方式一：分别启动（推荐用于开发）

**启动后端**（在 backend 目录）：
```bash
cd backend
uvicorn main:app --reload --port 8000
```

**启动前端**（在 frontend 目录）：
```bash
cd frontend
npm run dev
```

#### 方式二：一键启动（PowerShell）

```powershell
# 启动后端
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd D:\Food_recommand_system\backend; uvicorn main:app --reload --port 8000"

# 启动前端
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd D:\Food_recommand_system\frontend; npm run dev"
```

### 4. 访问项目

- **前端**: http://localhost:5173
- **后端 API**: http://localhost:8000
- **API 文档**: http://localhost:8000/docs

## 📝 环境配置

### 前端环境变量（可选）

创建 `frontend/.env` 文件：
```env
VITE_API_BASE_URL=http://localhost:8000
```

### 后端环境变量（可选）

创建 `backend/.env` 文件：
```env
DATABASE_URL=sqlite:///./food_system.db
SECRET_KEY=your-secret-key
```

## 🔧 常见问题

### 问题 1: antd 依赖缺失
```bash
cd frontend
npm install antd @ant-design/icons axios
```

### 问题 2: 端口被占用
修改启动命令中的端口号：
```bash
# 前端
npm run dev -- --port 5174

# 后端
uvicorn main:app --reload --port 8001
```

### 问题 3: CORS 跨域错误
确保后端已配置 CORS 中间件：
```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

## 📦 生产环境部署

### 前端打包

```bash
cd frontend
npm run dev
```

生成的文件在 `frontend/dist` 目录。

### 后端部署

```bash
cd backend
uvicorn main:app --host 0.0.0.0 --port 8000
```

## 🤝 贡献指南

欢迎提交 Issue 和 Pull Request！

## 📄 开源协议

MIT License

## 👨‍💻 作者

Yutong Su;
Jianing Liu;
Zijian Hu
(Beijing University of Technology)

---

⭐ 如果这个项目对你有帮助，欢迎 Star！
```

**使用说明：**
1. 将上述内容保存为 `README.md` 放在项目根目录 `D:\Food_recommand_system\`
2. 根据实际情况修改：
   - 仓库地址
   - 作者信息
   - 具体的后端启动命令
   - 数据库配置等