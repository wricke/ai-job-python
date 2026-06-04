# Render 部署说明

项目已经提供 `render.yaml`，可以用 Render Blueprint 直接创建 Web Service。

## 部署步骤

1. 先把本地代码推送到 GitHub：

```bash
git push origin main
```

2. 打开 Render Dashboard，选择 `New` -> `Blueprint`。

3. 选择 GitHub 仓库 `wricke/ai-job-python`。

4. Render 会读取仓库根目录的 `render.yaml`，创建服务 `ai-job-python`。

5. 首次创建时填写环境变量：

```text
DEEPSEEK_API_KEY=你的 DeepSeek API Key
```

`JWT_SECRET_KEY` 会由 Render 自动生成，不需要手动填写。

6. 等待构建完成后，访问 Render 分配的地址：

```text
https://你的服务名.onrender.com/
```

## 当前 Render 配置

```text
Build Command:
pip install -r requirements.txt

Start Command:
uvicorn app.main:app --host 0.0.0.0 --port $PORT

Health Check:
/actuator/health
```

## 数据库说明

如果不配置 `DATABASE_URL`，服务会使用 SQLite，适合演示和测试。

如果要让用户、简历、分析记录长期保存，建议在 Render 的 Environment 里额外配置：

```text
DATABASE_URL=mysql+pymysql://用户名:密码@主机:端口/数据库名?charset=utf8mb4
```

修改环境变量后，Render 会重新部署服务。
