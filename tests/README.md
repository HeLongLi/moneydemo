# 简易进销存系统自动化测试

本目录使用 Python + pytest + pytest-playwright 编写 Web 自动化回归测试。

## 启动后端

```powershell
cd E:\moneydemo\backend
uv run uvicorn main:app --reload
```

确认可以访问：

```text
http://127.0.0.1:8000
```

## 启动前端

```powershell
cd E:\moneydemo\frontend
npm run dev
```

确认可以访问：

```text
http://127.0.0.1:5173
```

## 运行测试

```powershell
cd E:\moneydemo\tests
uv run pytest -v --headed
```

如需无头运行：

```powershell
uv run pytest -v
```

## 覆盖流程

- 登录成功：打开登录页，输入 `admin / 123456`，断言跳转到商品管理页。
- 完整进销存流程：新增随机商品，查询商品，采购入库 100，库存查询断言库存为 100，销售出库 20，再次库存查询断言库存为 80。

测试数据使用随机商品名称和随机 SKU，运行结束后不删除数据，方便在页面和数据库中查看演示结果。
