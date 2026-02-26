#!/usr/bin/env python3
"""Quick test script for MCP server"""

from virabis_mcp_server import VirabisDesignServer

print("🧪 Testing Virabis Design MCP Server...")
print("-" * 50)

try:
    server = VirabisDesignServer()
    stats = server.get_stats()
    
    print("✅ Server başarıyla başlatıldı!")
    print(f"📊 Toplam doküman: {stats['total_documents']}")
    print(f"🔧 Model: {stats['model']}")
    print(f"✅ Durum: {stats['status']}")
    print("-" * 50)
    print("✅ Test başarılı!")
    
except Exception as e:
    print(f"❌ Hata: {e}")
    exit(1)
