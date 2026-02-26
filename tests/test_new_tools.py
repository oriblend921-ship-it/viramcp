#!/usr/bin/env python3
"""Test new MCP tools"""

import subprocess
import json
import sys

def test_mcp_tool(tool_name, arguments=None):
    """Test an MCP tool via subprocess"""
    if arguments is None:
        arguments = {}
    
    # MCP JSON-RPC request
    requests = [
        {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
        {"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}},
        {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": tool_name, "arguments": arguments}}
    ]
    
    # Run MCP server
    process = subprocess.Popen(
        [sys.executable, "virabis_mcp_server.py"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding='utf-8'
    )
    
    # Send requests
    input_data = "\n".join(json.dumps(req) for req in requests) + "\n"
    stdout, stderr = process.communicate(input=input_data, timeout=10)
    
    # Parse responses
    responses = []
    for line in stdout.strip().split('\n'):
        if line:
            try:
                responses.append(json.loads(line))
            except:
                pass
    
    return responses

print("=== TESTING NEW MCP TOOLS ===\n")

# Test 1: search_code
print("1️⃣ Testing search_code (C# only)...")
try:
    responses = test_mcp_tool("search_code", {"query": "DamageSystem ProcessHit", "language": "cs", "n_results": 3})
    if len(responses) >= 3:
        result = responses[2].get("result", {})
        content = result.get("content", [{}])[0].get("text", "")
        print(content[:500])
        print("✅ search_code works!\n")
    else:
        print("❌ Not enough responses\n")
except Exception as e:
    print(f"❌ Error: {e}\n")

# Test 2: get_component
print("2️⃣ Testing get_component...")
try:
    responses = test_mcp_tool("get_component", {"component_name": "CombatEntityNode"})
    if len(responses) >= 3:
        result = responses[2].get("result", {})
        content = result.get("content", [{}])[0].get("text", "")
        print(content[:500])
        print("✅ get_component works!\n")
    else:
        print("❌ Not enough responses\n")
except Exception as e:
    print(f"❌ Error: {e}\n")

# Test 3: list_bridge_components
print("3️⃣ Testing list_bridge_components...")
try:
    responses = test_mcp_tool("list_bridge_components", {})
    if len(responses) >= 3:
        result = responses[2].get("result", {})
        content = result.get("content", [{}])[0].get("text", "")
        print(content)
        print("✅ list_bridge_components works!\n")
    else:
        print("❌ Not enough responses\n")
except Exception as e:
    print(f"❌ Error: {e}\n")

print("=== TEST COMPLETE ===")
