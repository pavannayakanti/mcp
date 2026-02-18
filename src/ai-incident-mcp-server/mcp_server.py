from mcp.server import Server
from mcp.server.stdio import stdio_server

# Import tools so they get registered
import awslabs.ai_incident.tools  # noqa: F401

server = Server("ai-incident-mcp-server")

if __name__ == "__main__":
    print("🚨 AI Incident MCP Server starting (stdio mode)...")
    stdio_server(server)
