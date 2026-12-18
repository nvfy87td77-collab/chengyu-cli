# chengyu-cli

简单的中文成语查询与学习工具（CLI + Web）

## CLI 使用

```bash
python chengyu.py random
python chengyu.py search 画蛇
python chengyu.py list
```

## Web 服务（用于部署到隔离计算空间）

```bash
python web_server.py
# 访问 http://localhost:8080/random
# http://localhost:8080/search?q=画蛇
```

## 部署到隔离计算空间

1. 构建并推送镜像（平台不构建镜像）：

```bash
docker build -t ghcr.io/YOUR_USER/chengyu-cli:latest .
docker push ghcr.io/YOUR_USER/chengyu-cli:latest
```

2. 修改 `k8s/chengyu.yaml`：
   - 替换 `image:` 为你的镜像
   - 替换 `host:` 为你的空间主机名

3. 使用空间的 kubeconfig 部署：

```bash
kubectl --kubeconfig 你的kubeconfig apply -f k8s/chengyu.yaml
```

详见平台文档：https://docs.earnly.cn/kubeconfig

## 贡献

欢迎提交 PR 添加更多成语或功能！
