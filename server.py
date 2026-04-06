import os
import asyncio
from mcp.server.fastmcp import FastMCP

# Create an MCP server
mcp = FastMCP("KHLC-Mobile-Brain")

KNOWLEDGE_BASE_PATH = os.path.join(os.path.dirname(__file__), "knowledge")

def get_content(filename: str) -> str:
    path = os.path.join(KNOWLEDGE_BASE_PATH, filename)
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    return "File not found."

@mcp.tool()
def get_architecture_rules() -> str:
    \"\"\"Retrieve the architecture and naming standards for KHLC-Mobile.\"\"\"
    return get_content("architecture_rules.md")

@mcp.tool()
def get_data_models() -> str:
    \"\"\"Retrieve the data flow and model mapping information.\"\"\"
    return get_content("data_models.md")

@mcp.tool()
def get_business_logic(screen_name: str = "") -> str:
    \"\"\"Retrieve business logic for screens. Optionally filter by screen name.\"\"\"
    content = get_content("business_logic.md")
    if screen_name:
        # Simple logical filter
        lines = content.split('\n')
        result = []
        found = False
        for line in lines:
            if screen_name.lower() in line.lower() and ('🚩' in line or '###' in line):
                found = True
            elif found and ('🚩' in line or '##' in line):
                break
            if found:
                result.append(line)
        return "\n".join(result) if result else f"No logic found for {screen_name}"
    return content

@mcp.tool()
def get_module_registry() -> str:
    \"\"\"Retrieve the global module index and UseCase registry.\"\"\"
    return get_content("module_registry.md")

if __name__ == "__main__":
    mcp.run()
