#!/usr/bin/env python3
"""
Test script for Virabis MCP Server
"""

import json
import subprocess
import sys

def test_mcp_server():
    """Test MCP server with sample requests"""
    
    print("🧪 Testing Virabis MCP Server...")
    print("=" * 50)
    
    # Test 1: Get Stats
    print("\n1️⃣ Test: get_stats")
    request = {
        "method": "get_stats",
        "params": {}
    }
    
    try:
        result = subprocess.run(
            ["python", "virabis_mcp_server.py"],
            input=json.dumps(request) + "\n",
            capture_output=True,
            text=True,
            timeout=10
        )
        
        if result.stdout:
            response = json.loads(result.stdout.strip())
            print(f"✅ Response: {json.dumps(response, indent=2)}")
        else:
            print(f"❌ No output")
            if result.stderr:
                print(f"Error: {result.stderr}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    # Test 2: List Topics
    print("\n2️⃣ Test: list_design_topics")
    request = {
        "method": "list_design_topics",
        "params": {}
    }
    
    try:
        result = subprocess.run(
            ["python", "virabis_mcp_server.py"],
            input=json.dumps(request) + "\n",
            capture_output=True,
            text=True,
            timeout=10
        )
        
        if result.stdout:
            response = json.loads(result.stdout.strip())
            print(f"✅ Topics found: {len(response.get('topics', []))}")
            for topic in response.get('topics', [])[:3]:
                print(f"   - {topic}")
        else:
            print(f"❌ No output")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    # Test 3: Search
    print("\n3️⃣ Test: search_design_docs")
    request = {
        "method": "search_design_docs",
        "params": {
            "query": "combat system",
            "n_results": 2
        }
    }
    
    try:
        result = subprocess.run(
            ["python", "virabis_mcp_server.py"],
            input=json.dumps(request) + "\n",
            capture_output=True,
            text=True,
            timeout=10
        )
        
        if result.stdout:
            response = json.loads(result.stdout.strip())
            results = response.get('results', [])
            print(f"✅ Found {len(results)} results")
            for i, res in enumerate(results, 1):
                print(f"   {i}. {res['file']} (relevance: {res.get('relevance', 0):.2f})")
        else:
            print(f"❌ No output")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    # Test 4: Get Section
    print("\n4️⃣ Test: get_design_section")
    request = {
        "method": "get_design_section",
        "params": {
            "topic": "stealth"
        }
    }
    
    try:
        result = subprocess.run(
            ["python", "virabis_mcp_server.py"],
            input=json.dumps(request) + "\n",
            capture_output=True,
            text=True,
            timeout=10
        )
        
        if result.stdout:
            response = json.loads(result.stdout.strip())
            result_data = response.get('result')
            if result_data:
                print(f"✅ Found: {result_data['file']}")
                print(f"   Lines: {result_data.get('lines', 0)}")
                print(f"   Content preview: {result_data['content'][:100]}...")
            else:
                print(f"❌ No result found")
        else:
            print(f"❌ No output")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    print("\n" + "=" * 50)
    print("✅ Test completed!")

if __name__ == "__main__":
    test_mcp_server()
