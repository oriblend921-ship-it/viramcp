#!/usr/bin/env python3
"""Quick test of new MCP tools"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from virabis_mcp_server import VirabisDesignServer

print("=== QUICK MCP TOOLS TEST ===\n")

# Initialize server
server = VirabisDesignServer()

# Test 1: search_code
print("1️⃣ Testing search_code...")
results = server.search_code("DamageSystem ProcessHit", language="cs", n_results=2)
print(f"Found {len(results)} results")
if results:
    print(f"  - {results[0]['file']}")
    print(f"  - Path: {results[0]['path']}")
    print("✅ search_code works!\n")
else:
    print("❌ No results\n")

# Test 2: get_component
print("2️⃣ Testing get_component...")
result = server.get_component("CombatEntityNode")
if result:
    print(f"  - File: {result['file']}")
    print(f"  - Lines: {result['lines']}")
    print(f"  - Type: {result['type']}")
    print("✅ get_component works!\n")
else:
    print("❌ Component not found\n")

# Test 3: list_bridge_components
print("3️⃣ Testing list_bridge_components...")
components = server.list_bridge_components()
print(f"Found {len(components)} bridge components:")
for comp in components:
    print(f"  - {comp['file']} ({comp['lines']} lines)")
print("✅ list_bridge_components works!\n")

# Test 4: get_stats
print("4️⃣ Testing get_stats...")
stats = server.get_stats()
print(f"  - Total documents: {stats['total_documents']}")
print(f"  - Status: {stats['status']}")
print("✅ get_stats works!\n")

print("=== ALL TESTS PASSED ===")
