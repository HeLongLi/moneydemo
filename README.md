# 简易进销存系统自动化测试 Demo

这是一个用于面试展示的软件测试 Demo 项目，包含简易进销存 Web 系统和 Playwright 自动化测试。

## 项目结构

```text
backend/   FastAPI + SQLAlchemy + PyMySQL + MySQL 后端接口
frontend/  Vue 3 + Vite + Element Plus + Axios 前端页面
tests/     Python + pytest + pytest-playwright 自动化测试
```

## 功能范围

- 登录
- 商品新增与查询
- 采购入库
- 销售出库
- 库存查询
- Web 端到端自动化回归测试

## 启动后端

启动前请确认本地 MySQL 已创建数据库：

```sql
CREATE DATABASE inventory_demo DEFAULT CHARACTER SET utf8mb4;
```

启动命令：

```powershell
cd backend
uv run uvicorn main:app --reload
```

后端地址：

```text
http://127.0.0.1:8000
http://127.0.0.1:8000/docs
```

## 启动前端

```powershell
cd frontend
npm install
npm run dev
```

前端地址：

```text
http://localhost:5173/login
```

默认账号：

```text
admin / 123456
```

## 运行自动化测试

测试前请确认后端和前端服务都已启动。

```powershell
cd tests
uv run pytest -v --headed
```

无头模式：

```powershell
uv run pytest -v
```

## 测试覆盖

- 登录成功测试
- 完整进销存流程测试：
  登录 -> 新增随机商品 -> 查询商品 -> 采购入库 100 -> 校验库存 100 -> 销售出库 20 -> 校验库存 80

## 测试设计要点

- 使用 `data-testid` 定位页面关键元素，提升自动化脚本稳定性。
- 使用随机商品名称和随机 SKU 构造测试数据，避免重复数据影响用例执行。
- 对页面跳转、成功提示、商品列表和库存数值变化进行断言。
