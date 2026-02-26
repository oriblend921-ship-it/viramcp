#!/usr/bin/env python3
"""
Virabis MCP Server v1.2.0 - 10 Uzman Strateji Motoru
ChromaDB + BGE-M3 ile tasarım dokümanlarına MCP üzerinden erişim

Uzman Kadrosu:
- Atlas: Incremental Indexing (Kütüphaneci)
- Pulse: EKG Health Monitor (EKG Teknisyeni)
- Nova: Dynamic Threshold (Astrofizikçi)
- Orion: 3-Move-Ahead Cache (Satranç Ustası)
- Echo: Beat-Matching Scheduler (DJ)
- Cipher: Selective Encryption (Kriptograf)
- Zephyr: Adaptive Flow Control (Rüzgar Sörfçüsü)
- Kira: Anomaly Detection (Dedektif)
- Mira: Progressive Memory Release (Maratoncu)
- Quark: First-Principles Hybrid Search (Fizikçi)
"""

import sys
import json
import time
import hashlib
from pathlib import Path
from typing import List, Dict, Optional, Any
from datetime import datetime
from collections import deque, defaultdict

# Import v2 indexer with all experts
from vector_indexer import (
    AtlasIndexer, AtlasIncrementalTracker, PulseHealthMonitor,
    NovaDynamicThreshold, OrionPredictiveCache, EchoBeatScheduler,
    CipherSelectiveEncryption, ZephyrFlowControl, KiraAnomalyDetector,
    MiraMemoryManager, QuarkHybridSearch
)

DB_PATH = Path(__file__).parent / "atlas_vector_db"
MODEL_NAME = "bge-m3"
COLLECTION_NAME = "virabis_memory"
MCP_VERSION = "2024-11-05"

class VirabisDesignServer:
    """MCP Server v1.2.0 - 10 Uzmanlı Stratejik Arama Motoru"""
    
    def __init__(self):
        self.indexer = AtlasIndexer()
        self.incremental_tracker = self.indexer.incremental_tracker
        self.health_monitor = self.indexer.health_monitor
        self.dynamic_threshold = self.indexer.dynamic_threshold
        self.predictive_cache = self.indexer.predictive_cache
        self.flow_control = self.indexer.flow_control
        self.anomaly_detector = self.indexer.anomaly_detector
        self.hybrid_search = self.indexer.hybrid_search
        self.embedding_cache = {}
        self.embedding_cache_max = 100
        self.log_info("Virabis MCP Server v1.2.0 started - 10 Experts Active")
    
    def get_embedding(self, text: str) -> Optional[List[float]]:
        cache_key = hashlib.md5(text.encode()).hexdigest()
        if cache_key in self.embedding_cache:
            self.health_monitor.record_cache(True)
            return self.embedding_cache[cache_key]
        self.health_monitor.record_cache(False)
        embedding = self.indexer.get_embedding(text)
        if embedding:
            if len(self.embedding_cache) >= self.embedding_cache_max:
                oldest = next(iter(self.embedding_cache))
                del self.embedding_cache[oldest]
            self.embedding_cache[cache_key] = embedding
        return embedding
    
    def search_design_docs(self, query: str, n_results: int = 5, user_id: str = "default") -> List[Dict]:
        start_time = time.time()
        anomaly = self.anomaly_detector.record_query(user_id, query)
        if anomaly:
            self.log_info(f"[KIRA] {anomaly}")
        results = self.indexer.search(query, n_results, user_id)
        duration = time.time() - start_time
        self.health_monitor.record_search(duration, query, len(results))
        self.flow_control.record_latency(duration * 1000)
        return results
    
    def get_design_section(self, topic: str) -> Optional[Dict]:
        topic_map = {
            "proje": "01_PROJE_AMACI.md",
            "mimari": "02_MIMARI_AYRIM.md",
            "combat": "03_COMBAT_CORE_MODULLER.md",
            "stealth": "04_STEALTH_SISTEM.md",
            "multi-hit": "05_MULTI_HIT_SISTEM.md",
            "friendly-fire": "06_FRIENDLY_FIRE.md",
            "data-driven": "07_DATA_DRIVEN_FELSEFE.md",
            "recoil": "08_RECOIL_SISTEM.md",
            "progression": "09_PROGRESSION_YAPISI.md",
            "roadmap": "10_ASAMALI_GELISIM_PLANI.md",
            "prensipler": "11_TASARIM_PRENSIPLERI.md",
            "durum": "12_SUANKI_DURUM.md"
        }
        filename = topic_map.get(topic.lower())
        if not filename:
            results = self.search_design_docs(topic, n_results=1)
            return results[0] if results else None
        try:
            all_docs = self.indexer.collection.get()
            for i, doc_id in enumerate(all_docs["ids"]):
                if filename in doc_id:
                    return {
                        "file": all_docs["metadatas"][i]["name"],
                        "path": all_docs["metadatas"][i]["path"],
                        "content": all_docs["documents"][i],
                        "lines": all_docs["metadatas"][i].get("lines", 0)
                    }
        except Exception as e:
            self.log_error(f"Get section failed: {e}")
        return None
    
    def list_design_topics(self) -> List[str]:
        return [
            "proje - Proje Amaci ve Ozellikler",
            "mimari - Core vs Gameplay Ayrimi",
            "combat - Combat Core Modulleri",
            "stealth - Stealth Sistem Tasarimi",
            "multi-hit - Multi-Hit Sistem (Pompali)",
            "friendly-fire - Team Sistemi",
            "data-driven - Data-Driven Felsefe",
            "recoil - Recoil Sistem",
            "progression - Progression Yapisi",
            "roadmap - Asamali Gelisim Plani",
            "prensipler - Tasarim Prensipleri",
            "durum - Su Anki Durum"
        ]
    
    def get_stats(self) -> Dict:
        return self.indexer.get_stats()
    
    def get_health_dashboard(self) -> str:
        return self.indexer.get_health_dashboard()
    
    def search_code(self, query: str, language: str = "all", n_results: int = 5, user_id: str = "default") -> List[Dict]:
        results = self.indexer.search(query, n_results * 3, user_id)
        filtered = []
        for res in results:
            file_type = res.get("type", "")
            if language == "cs" and file_type != ".cs":
                continue
            elif language == "gd" and file_type != ".gd":
                continue
            elif language == "all" and file_type not in [".cs", ".gd"]:
                continue
            if "type" not in res:
                res["type"] = Path(res.get("path", "")).suffix
            filtered.append(res)
            if len(filtered) >= n_results:
                break
        return filtered
    
    def get_component(self, component_name: str) -> Optional[Dict]:
        try:
            all_docs = self.indexer.collection.get()
            for i, doc_id in enumerate(all_docs["ids"]):
                filename = all_docs["metadatas"][i]["name"]
                if component_name.lower() in filename.lower():
                    return {
                        "file": filename,
                        "path": all_docs["metadatas"][i]["path"],
                        "content": all_docs["documents"][i],
                        "lines": all_docs["metadatas"][i].get("lines", 0),
                        "type": all_docs["metadatas"][i].get("type", "")
                    }
            results = self.search_code(component_name, n_results=1)
            return results[0] if results else None
        except Exception as e:
            self.log_error(f"Get component failed: {e}")
            return None
    
    def list_bridge_components(self) -> List[Dict]:
        try:
            all_docs = self.indexer.collection.get()
            bridge_keywords = ["Combat", "CombatEntityNode", "CombatSystemNode"]
            bridge_components = []
            for i, doc_id in enumerate(all_docs["ids"]):
                path = all_docs["metadatas"][i]["path"]
                filename = all_docs["metadatas"][i]["name"]
                file_type = all_docs["metadatas"][i].get("type", "")
                if file_type == ".cs" and any(kw in path or kw in filename for kw in bridge_keywords):
                    bridge_components.append({
                        "file": filename,
                        "path": path,
                        "lines": all_docs["metadatas"][i].get("lines", 0),
                        "type": file_type
                    })
            return sorted(bridge_components, key=lambda x: x["file"])
        except Exception as e:
            self.log_error(f"List bridge components failed: {e}")
            return []
    
    def trigger_incremental_indexing(self) -> Dict:
        try:
            self.indexer.process_files(incremental=True)
            return {"status": "success", "message": "Incremental indexing completed", "stats": self.get_stats()}
        except Exception as e:
            return {"status": "error", "message": str(e)}
    
    def get_predictions(self, query: str) -> List[str]:
        return self.predictive_cache.get_predictions(query)
    
    def log_error(self, message: str):
        print(json.dumps({"error": message}), file=sys.stderr, flush=True)
    
    def log_info(self, message: str):
        print(json.dumps({"info": message}), file=sys.stderr, flush=True)
    
    def handle_initialize(self, params: Dict) -> Dict:
        return {
            "protocolVersion": MCP_VERSION,
            "capabilities": {"tools": {}},
            "serverInfo": {
                "name": "virabis-design",
                "version": "1.2.0",
                "experts": ["Atlas", "Pulse", "Nova", "Orion", "Echo", "Cipher", "Zephyr", "Kira", "Mira", "Quark"]
            }
        }
    
    def handle_tools_list(self, params: Dict) -> Dict:
        return {
            "tools": [
                {
                    "name": "search_design_docs",
                    "description": "Tasarim dokumanlarinda HYBRID semantik arama yap (Quark + Nova)",
                    "inputSchema": {
                        "type": "object",
                        "properties": {
                            "query": {"type": "string", "description": "Arama sorgusu"},
                            "n_results": {"type": "number", "default": 5}
                        },
                        "required": ["query"]
                    }
                },
                {
                    "name": "get_design_section",
                    "description": "Belirli bir tasarim konusunu getir",
                    "inputSchema": {
                        "type": "object",
                        "properties": {
                            "topic": {"type": "string", "description": "Konu adi"}
                        },
                        "required": ["topic"]
                    }
                },
                {
                    "name": "list_design_topics",
                    "description": "Tum tasarim konularini listele",
                    "inputSchema": {"type": "object", "properties": {}}
                },
                {
                    "name": "get_stats",
                    "description": "Detayli veritabani istatistiklerini getir (10 uzmanli)",
                    "inputSchema": {"type": "object", "properties": {}}
                },
                {
                    "name": "search_code",
                    "description": "C# ve GDScript kod dosyalarinda HYBRID arama yap",
                    "inputSchema": {
                        "type": "object",
                        "properties": {
                            "query": {"type": "string"},
                            "language": {"type": "string", "default": "all"},
                            "n_results": {"type": "number", "default": 5}
                        },
                        "required": ["query"]
                    }
                },
                {
                    "name": "get_component",
                    "description": "Belirli bir componentin kodunu getir",
                    "inputSchema": {
                        "type": "object",
                        "properties": {
                            "component_name": {"type": "string"}
                        },
                        "required": ["component_name"]
                    }
                },
                {
                    "name": "list_bridge_components",
                    "description": "Godot bridge layer componentlerini listele",
                    "inputSchema": {"type": "object", "properties": {}}
                },
                {
                    "name": "get_health_dashboard",
                    "description": "EKG saglik dashboardu goster (Pulse)",
                    "inputSchema": {"type": "object", "properties": {}}
                },
                {
                    "name": "trigger_incremental_indexing",
                    "description": "Incremental indexing tetikle (Atlas)",
                    "inputSchema": {"type": "object", "properties": {}}
                },
                {
                    "name": "get_predictions",
                    "description": "3-Move-Ahead ongoruleri goster (Orion)",
                    "inputSchema": {
                        "type": "object",
                        "properties": {
                            "query": {"type": "string"}
                        },
                        "required": ["query"]
                    }
                }
            ]
        }
    
    def handle_tools_call(self, params: Dict) -> Dict:
        tool_name = params.get("name")
        arguments = params.get("arguments", {})
        
        if tool_name == "search_design_docs":
            query = arguments.get("query", "")
            n_results = arguments.get("n_results", 5)
            results = self.search_design_docs(query, n_results)
            content_text = f"🔍 Hybrid Arama: '{query}' (Quark + Nova)\n\n"
            for i, res in enumerate(results, 1):
                content_text += f"{i}. 📄 {res['file']} {res['confidence_emoji']} %{res['confidence']}\n"
                content_text += f"   🎯 Hybrid Score: {res.get('hybrid_score', 0):.3f}\n"
                content_text += f"   📍 {res['path']}\n"
                content_text += f"   📝 {res['content'][:200]}...\n\n"
            return {"content": [{"type": "text", "text": content_text}]}
        
        elif tool_name == "get_design_section":
            topic = arguments.get("topic", "")
            result = self.get_design_section(topic)
            if result:
                content_text = f"📄 {result['file']}\n📍 {result['path']}\n📊 {result.get('lines', 0)} satir\n\n{result['content']}"
                return {"content": [{"type": "text", "text": content_text}]}
            else:
                return {"content": [{"type": "text", "text": f"❌ '{topic}' bulunamadi"}]}
        
        elif tool_name == "list_design_topics":
            topics = self.list_design_topics()
            content_text = "📚 Tasarim Konulari:\n\n" + "\n".join([f"• {t}" for t in topics])
            return {"content": [{"type": "text", "text": content_text}]}
        
        elif tool_name == "get_stats":
            stats = self.get_stats()
            content_text = f"""📊 Virabis v1.2.0 - 10 Uzman Istatistikleri

📁 Veritabani:
   • Toplam: {stats.get('total_documents', 0)} dokuman
   • Collection: {stats.get('collection_name', 'N/A')}

💓 Saglik (Pulse):
   • Durum: {stats.get('health_status', {}).get('status', 'N/A')}
   • Yanit: {stats.get('health_status', {}).get('avg_response_ms', 0)}ms
   • Cache Hit: %{stats.get('health_status', {}).get('cache_hit_rate', 0)}

💾 Bellek (Mira):
   • Kullanim: %{stats.get('memory', {}).get('percent', 0)}

🎯 Onbellek (Orion):
   • Cache Boyutu: {stats.get('cache_size', 0)}

🔍 Anomali (Kira):
   • Supheli Kullanici: {stats.get('anomalous_users', 0)}
"""
            return {"content": [{"type": "text", "text": content_text}]}
        
        elif tool_name == "search_code":
            query = arguments.get("query", "")
            language = arguments.get("language", "all")
            n_results = arguments.get("n_results", 5)
            results = self.search_code(query, language, n_results)
            lang_emoji = {"cs": "🔷", "gd": "🟢", "all": "💻"}
            content_text = f"{lang_emoji.get(language, '💻')} Hybrid Kod Aramasi: '{query}'\n\n"
            if results:
                for i, res in enumerate(results, 1):
                    content_text += f"{i}. 📄 {res['file']} ({res['lines']} satir) {res['confidence_emoji']} %{res['confidence']}\n"
                    content_text += f"   🎯 Hybrid Score: {res.get('hybrid_score', 0):.3f}\n"
                    content_text += f"   📍 {res['path']}\n"
                    content_text += f"   📝 {res['content'][:300]}...\n\n"
            else:
                content_text += "❌ Sonuc bulunamadi\n"
            return {"content": [{"type": "text", "text": content_text}]}
        
        elif tool_name == "get_component":
            component_name = arguments.get("component_name", "")
            result = self.get_component(component_name)
            if result:
                content_text = f"📄 {result['file']}\n📍 {result['path']}\n📊 {result.get('lines', 0)} satir\n🔷 {result.get('type', 'N/A')}\n\n```{result.get('type', '').replace('.', '')}\n{result['content']}\n```"
                return {"content": [{"type": "text", "text": content_text}]}
            else:
                return {"content": [{"type": "text", "text": f"❌ '{component_name}' bulunamadi"}]}
        
        elif tool_name == "list_bridge_components":
            components = self.list_bridge_components()
            content_text = "🌉 Bridge Layer Components:\n\n"
            if components:
                for comp in components:
                    content_text += f"• {comp['file']} ({comp['lines']} satir)\n  📍 {comp['path']}\n\n"
            else:
                content_text += "❌ Bridge component bulunamadi\n"
            return {"content": [{"type": "text", "text": content_text}]}
        
        elif tool_name == "get_health_dashboard":
            dashboard = self.get_health_dashboard()
            return {"content": [{"type": "text", "text": dashboard}]}
        
        elif tool_name == "trigger_incremental_indexing":
            result = self.trigger_incremental_indexing()
            if result["status"] == "success":
                content_text = f"✅ {result['message']}\n\n📊 Istatistikler:\n   • Toplam: {result.get('stats', {}).get('total_documents', 0)}\n   • Cache: {result.get('stats', {}).get('cache_size', 0)}"
            else:
                content_text = f"❌ Hata: {result.get('message', 'Unknown')}"
            return {"content": [{"type": "text", "text": content_text}]}
        
        elif tool_name == "get_predictions":
            query = arguments.get("query", "")
            predictions = self.get_predictions(query)
            if predictions:
                content_text = f"♟️ Orion 3-Move-Ahead Ongoruleri: '{query}'\n\n"
                for i, pred in enumerate(predictions, 1):
                    content_text += f"{i}. 🔮 {pred}\n"
            else:
                content_text = f"🔮 '{query}' icin henuz ongoru olusmadi."
            return {"content": [{"type": "text", "text": content_text}]}
        
        else:
            return {"content": [{"type": "text", "text": f"❌ Bilinmeyen tool: {tool_name}"}]}
    
    def handle_request(self, request: Dict) -> Dict:
        method = request.get("method")
        params = request.get("params", {})
        request_id = request.get("id")
        try:
            if method == "initialize":
                result = self.handle_initialize(params)
            elif method == "tools/list":
                result = self.handle_tools_list(params)
            elif method == "tools/call":
                result = self.handle_tools_call(params)
            else:
                return {"jsonrpc": "2.0", "id": request_id, "error": {"code": -32601, "message": f"Method not found: {method}"}}
            return {"jsonrpc": "2.0", "id": request_id, "result": result}
        except Exception as e:
            self.log_error(f"Error handling {method}: {e}")
            return {"jsonrpc": "2.0", "id": request_id, "error": {"code": -32603, "message": f"Internal error: {str(e)}"}}

def main():
    import io
    sys.stdin = io.TextIOWrapper(sys.stdin.buffer, encoding='utf-8')
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', line_buffering=True)
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', line_buffering=True)
    server = VirabisDesignServer()
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            request = json.loads(line)
            response = server.handle_request(request)
            print(json.dumps(response, ensure_ascii=False), flush=True)
        except json.JSONDecodeError as e:
            server.log_error(f"Invalid JSON: {e}")
            print(json.dumps({"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": f"Parse error: {str(e)}"}}, ensure_ascii=False), flush=True)
        except Exception as e:
            server.log_error(f"Server error: {e}")
            print(json.dumps({"jsonrpc": "2.0", "id": None, "error": {"code": -32603, "message": f"Internal error: {str(e)}"}}, ensure_ascii=False), flush=True)

if __name__ == "__main__":
    main()
