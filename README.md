# MCP Tester - MCP 验证工具

一个简单易用的 MCP (Model Context Protocol) 服务器测试和验证工具。
<img width="2880" height="1462" alt="01fc1569534c2c2ab56be461f4632ac1" src="https://github.com/user-attachments/assets/04f573c9-ef6c-40f5-8773-87f4d7ba0d2e" />
<img width="2880" height="1462" alt="4c99851edcde8957b18fbc5864d85cb2" src="https://github.com/user-attachments/assets/a93ce01a-49c6-444d-b098-f5659a78fc80" />
<img width="2880" height="1462" alt="b6b84beb37d3e0519b861428510a1668" src="https://github.com/user-attachments/assets/940122e9-93d1-4827-9218-57781c83fefb" />


## ✨ 功能特性

- 🔌 **快速连接** - 一键连接任意 MCP 服务器
- 📋 **工具浏览** - 自动获取并展示所有可用工具
- ⚙️ **参数配置** - 动态生成参数输入表单，带详细说明
- 🚀 **工具调用** - 发送请求并查看实时响应
- 🎨 **美观界面** - 现代化深色主题 UI
- 📱 **响应式设计** - 支持桌面和移动端

## 🚀 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 启动服务

```bash
python main.py
```

### 3. 打开浏览器

访问 `http://localhost:8000`

## 📖 使用说明

### 连接 MCP 服务器

1. 输入服务器名称（任意名称，用于标识）
2. 输入 MCP 服务器 URL
3. 点击"连接并获取工具"

### 浏览和选择工具

- 连接成功后，所有可用工具会以卡片形式展示
- 点击任意工具卡片查看详情

### 调用工具

1. 选择工具后，查看参数说明
2. 在 JSON 编辑器中填写参数
3. 点击"调用工具"
4. 查看响应结果

## 🛠️ 技术栈

- **后端**: FastAPI + Python
- **MCP 客户端**: langchain-mcp-adapters + modelcontextprotocol
- **前端**: 原生 HTML/CSS/JavaScript

## 📁 项目结构

```
mcp-tester-python/
├── main.py              # FastAPI 后端主文件
├── requirements.txt      # Python 依赖
├── static/
│   └── index.html       # 前端界面
├── test_connection.py   # 连接测试脚本
├── test_tool_call.py   # 工具调用测试脚本
└── README.md           # 项目说明
```

## 🔧 配置示例

### 测试魔塔社区 MCP

```json
{
  "mcpServers": {
    "12306-mcp": {
      "type": "streamable_http",
      "url": "https://mcp.api-inference.modelscope.net/xxx/mcp"
    }
  }
}
```

### 测试本地 MCP

```json
{
  "mcpServers": {
    "local-mcp": {
      "type": "streamable_http",
      "url": "http://127.0.0.1:8000/mcp"
    }
  }
}
```

## 📝 开发说明

### 运行测试脚本

```bash
# 测试连接
python test_connection.py

# 测试工具调用
python test_tool_call.py
```

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

MIT License

## 🙏 致谢

- [Model Context Protocol](https://modelcontextprotocol.io/)
- [LangChain MCP Adapters](https://python.langchain.com/docs/integrations/tools/mcp/)

---

**注意**: 此工具仅用于开发和测试 MCP 服务器，不建议在生产环境中使用。
