from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import Dict, Any, Optional
import json

app = FastAPI(title="MCP Tester")

class ConnectRequest(BaseModel):
    name: str
    url: str

class ToolCallRequest(BaseModel):
    server_name: str
    server_url: str
    tool_name: str
    arguments: Dict[str, Any]

# 存储活动的 MCP 客户端
mcp_clients: Dict[str, Any] = {}

@app.get("/")
async def read_root():
    return FileResponse("static/index.html")

@app.post("/api/connect")
async def connect_server(request: ConnectRequest):
    try:
        from langchain_mcp_adapters.client import MultiServerMCPClient
        
        config = {
            request.name: {
                "url": request.url,
                "transport": "streamable_http",
            }
        }
        
        mcp_client = MultiServerMCPClient(config)
        
        tools = await mcp_client.get_tools(server_name=request.name)
        
        mcp_clients[request.name] = {
            "client": mcp_client,
            "config": config,
            "tools": tools
        }
        
        tools_list = []
        for tool in tools:
            # 更好地获取工具的输入 schema
            input_schema = {}
            if hasattr(tool, "args_schema") and tool.args_schema:
                if hasattr(tool.args_schema, "model_json_schema"):
                    input_schema = tool.args_schema.model_json_schema()
                elif hasattr(tool.args_schema, "schema"):
                    input_schema = tool.args_schema.schema()
                elif isinstance(tool.args_schema, dict):
                    input_schema = tool.args_schema
            
            tool_dict = {
                "name": tool.name,
                "description": tool.description or "",
                "inputSchema": input_schema
            }
            tools_list.append(tool_dict)
        
        return {"success": True, "tools": tools_list}
    except ImportError as e:
        raise HTTPException(status_code=500, detail=f"请先安装依赖: pip install langchain-mcp-adapters modelcontextprotocol")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/tools/call")
async def call_tool(request: ToolCallRequest):
    try:
        if request.server_name not in mcp_clients:
            raise HTTPException(status_code=400, detail="请先连接服务器")
        
        mcp_client = mcp_clients[request.server_name]["client"]
        
        tools = await mcp_client.get_tools(server_name=request.server_name)
        
        target_tool = None
        for tool in tools:
            if tool.name == request.tool_name:
                target_tool = tool
                break
        
        if not target_tool:
            raise HTTPException(status_code=404, detail=f"工具 {request.tool_name} 不存在")
        
        result = await target_tool.ainvoke(request.arguments)
        
        return {"success": True, "result": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

try:
    app.mount("/static", StaticFiles(directory="static"), name="static")
except Exception:
    pass

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
