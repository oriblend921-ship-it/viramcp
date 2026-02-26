#!/usr/bin/env python3
"""
Test Virabis MCP Server with proper MCP protocol
"""

import json
import subprocess
import sys

def send_request(proc, method, params=None, request_id=1):
    """Send MCP JSON-RPC request"""
    request = {
        "jsonrpc": "2.0",
        "id": request_id,
        "method": method
    }
    if params:
        request["params"] = params
    
    request_json = json.dumps(request) + "\n"
    proc.stdin.write(request_json)
    proc.stdin.flush()
    
    # Read response
    response_line = proc.stdout.readline()
    if response_line:
        return json.loads(response_line)
    return None

def test_mcp_server():
    """Test MCP server with proper protocol"""
    print("🧪 Testing Virabis MCP Server (MCP Protocol)")
    print("=" * 50)
    
    # Start server process with UTF-8 encoding
    import os
    env = os.environ.copy()
    env['PYTHONIOENCODING'] = 'utf-8'
    
    proc = subprocess.Popen(
        ["python", "virabis_mcp_server.py"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding='utf-8',
        bufsize=1,
        env=env
    )
    
    try:
        # Test 1: Initialize
        print("\n1️⃣ Test: initialize")
        response = send_request(proc, "initialize", {
            "protocolVersion": "2024-11-05",
            "capabilities": {},
            "clientInfo": {
                "name": "test-client",
                "version": "1.0.0"
            }
        }, request_id=1)
        
        if response and "result" in response:
            print(f"✅ Server initialized")
            print(f"   Protocol: {response['result'].get('protocolVersion')}")
            print(f"   Server: {response['result'].get('serverInfo', {}).get('name')}")
        else:
            print(f"❌ Initialize failed: {response}")
            return
        
        # Test 2: List tools
        print("\n2️⃣ Test: tools/list")
        response = send_request(proc, "tools/list", {}, request_id=2)
        
        if response and "result" in response:
            tools = response['result'].get('tools', [])
            print(f"✅ Found {len(tools)} tools:")
            for tool in tools:
                print(f"   - {tool['name']}")
        else:
            print(f"❌ tools/list failed: {response}")
        
        # Test 3: Call search_design_docs
        print("\n3️⃣ Test: tools/call (search_design_docs)")
        response = send_request(proc, "tools/call", {
            "name": "search_design_docs",
            "arguments": {
                "query": "combat system",
                "n_results": 2
            }
        }, request_id=3)
        
        if response and "result" in response:
            content = response['result'].get('content', [])
            if content:
                print(f"✅ Search successful:")
                print(content[0].get('text', '')[:200] + "...")
        else:
            print(f"❌ search failed: {response}")
        
        # Test 4: Call get_design_section
        print("\n4️⃣ Test: tools/call (get_design_section)")
        response = send_request(proc, "tools/call", {
            "name": "get_design_section",
            "arguments": {
                "topic": "stealth"
            }
        }, request_id=4)
        
        if response and "result" in response:
            content = response['result'].get('content', [])
            if content:
                text = content[0].get('text', '')
                print(f"✅ Section retrieved:")
                print(text[:200] + "...")
        else:
            print(f"❌ get_section failed: {response}")
        
        # Test 5: Call list_design_topics
        print("\n5️⃣ Test: tools/call (list_design_topics)")
        response = send_request(proc, "tools/call", {
            "name": "list_design_topics",
            "arguments": {}
        }, request_id=5)
        
        if response and "result" in response:
            content = response['result'].get('content', [])
            if content:
                print(f"✅ Topics listed:")
                print(content[0].get('text', '')[:200] + "...")
        else:
            print(f"❌ list_topics failed: {response}")
        
        print("\n" + "=" * 50)
        print("✅ All tests completed!")
    
    except Exception as e:
        print(f"\n❌ Test error: {e}")
    
    finally:
        proc.terminate()
        proc.wait()

if __name__ == "__main__":
    test_mcp_server()
