import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient

async def test_mcp_connection():
    config = {
        "12306-mcp": {
            "url": "https://mcp.api-inference.modelscope.net/a551307381bd4b/mcp",
            "transport": "streamable_http",
        }
    }
    
    print("[INFO] 正在连接 12306 MCP...")
    print(f"[INFO] URL: {config['12306-mcp']['url']}")
    
    try:
        mcp_client = MultiServerMCPClient(config)
        
        print("[INFO] 正在获取工具列表...")
        tools = await mcp_client.get_tools(server_name="12306-mcp")
        
        print(f"[SUCCESS] 连接成功！找到了 {len(tools)} 个工具")
        print("\n工具列表：")
        print("=" * 50)
        for i, tool in enumerate(tools, 1):
            print(f"{i}. {tool.name}")
            print(f"   描述: {tool.description[:100]}..." if tool.description else "   描述: (无)")
            print("-" * 50)
            
    except Exception as e:
        print(f"[ERROR] 连接失败: {type(e).__name__}: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_mcp_connection())
