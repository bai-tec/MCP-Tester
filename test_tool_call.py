import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient

async def test_tool_call():
    config = {
        "12306-mcp": {
            "url": "https://mcp.api-inference.modelscope.net/a551307381bd4b/mcp",
            "transport": "streamable_http",
        }
    }
    
    print("[INFO] 正在连接 12306 MCP...")
    
    try:
        mcp_client = MultiServerMCPClient(config)
        tools = await mcp_client.get_tools(server_name="12306-mcp")
        
        print(f"[SUCCESS] 连接成功！找到了 {len(tools)} 个工具")
        
        # 测试获取当前日期
        get_date_tool = next((t for t in tools if t.name == "get-current-date"), None)
        if get_date_tool:
            print("\n[INFO] 正在测试 get-current-date 工具...")
            result = await get_date_tool.ainvoke({})
            print(f"[SUCCESS] 工具调用成功！结果: {result}")
        
        # 测试查询北京的车站
        get_station_tool = next((t for t in tools if t.name == "get-station-code-of-citys"), None)
        if get_station_tool:
            print("\n[INFO] 正在测试 get-station-code-of-citys 工具（查询北京）...")
            result = await get_station_tool.ainvoke({"city": "北京"})
            print(f"[SUCCESS] 工具调用成功！结果: {result}")
            
    except Exception as e:
        print(f"[ERROR] 失败: {type(e).__name__}: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_tool_call())
