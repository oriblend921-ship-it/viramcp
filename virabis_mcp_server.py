#!/usr/bin/env python3
"""
Virabis MCP Server - Tasarım Dokümanları Semantik Arama
ChromaDB + BGE-M3 ile tasarım dokümanlarına MCP üzerinden erişim
MCP Protocol compliant
"""

import sys
import json
import chromadb
from pathlib import Path
from typing import List, Dict, Optional, Any
import ollama

# Yapılandırma
# Veritabanı yolu - proje klasöründe oluşturulur
DB_PATH = Path(__file__).parent / "atlas_vector_db"
MODEL_NAME = "bge-m3"
COLLECTION_NAME = "virabis_memory"

# MCP Protocol version
MCP_VERSION = "2024-11-05"

class VirabisDesignServer:
    """MCP Server for Virabis Design Documents"""
    
    def __init__(self):
        try:
            self.client = chromadb.PersistentClient(path=str(DB_PATH))
            self.collection = self.client.get_collection(COLLECTION_NAME)
        except Exception as e:
            self.log_error(f"Database initialization failed: {e}")
            sys.exit(1)
    
    def get_embedding(self, text: str) -> Optional[List[float]]:
        """Generate embedding using Ollama BGE-M3"""
        try:
            response = ollama.embeddings(model=MODEL_NAME, prompt=text)
            return response["embedding"]
        except Exception as e:
            self.log_error(f"Embedding generation failed: {e}")
            return None
    
    def search_design_docs(self, query: str, n_results: int = 5) -> List[Dict]:
        """
        Tasarım dokümanlarında semantik arama yap
        
        Args:
            query: Arama sorgusu (örn: "stealth sistem nasıl çalışır")
            n_results: Döndürülecek sonuç sayısı
            
        Returns:
            List of matching documents with metadata and confidence scores
        """
        embedding = self.get_embedding(query)
        if not embedding:
            return []
        
        try:
            results = self.collection.query(
                query_embeddings=[embedding],
                n_results=n_results
            )
            
            formatted_results = []
            for i in range(len(results['ids'][0])):
                # Calculate confidence score (0-100%)
                distance = results['distances'][0][i] if 'distances' in results else 0.5
                confidence = max(0, min(100, int((1.0 - distance) * 100)))
                
                # Determine confidence level emoji
                if confidence >= 85:
                    confidence_emoji = "🟢"
                elif confidence >= 70:
                    confidence_emoji = "🟡"
                else:
                    confidence_emoji = "🔴"
                
                formatted_results.append({
                    "file": results['metadatas'][0][i]['name'],
                    "path": results['metadatas'][0][i]['path'],
                    "content": results['documents'][0][i],
                    "lines": results['metadatas'][0][i].get('lines', 0),
                    "relevance": 1.0 - distance if 'distances' in results else 0.0,
                    "confidence": confidence,
                    "confidence_emoji": confidence_emoji
                })
            
            return formatted_results
        except Exception as e:
            self.log_error(f"Search failed: {e}")
            return []
    
    def get_design_section(self, topic: str) -> Optional[Dict]:
        """
        Belirli bir tasarım konusunu getir
        
        Args:
            topic: Konu adı (örn: "stealth", "combat", "progression")
            
        Returns:
            Document content and metadata
        """
        # Topic'e göre dosya adı eşleştir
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
            # Fallback: Semantik arama yap
            results = self.search_design_docs(topic, n_results=1)
            return results[0] if results else None
        
        # Dosyayı direkt getir
        try:
            all_docs = self.collection.get()
            for i, doc_id in enumerate(all_docs['ids']):
                if filename in doc_id:
                    return {
                        "file": all_docs['metadatas'][i]['name'],
                        "path": all_docs['metadatas'][i]['path'],
                        "content": all_docs['documents'][i],
                        "lines": all_docs['metadatas'][i].get('lines', 0)
                    }
        except Exception as e:
            self.log_error(f"Get section failed: {e}")
        
        return None
    
    def list_design_topics(self) -> List[str]:
        """Tüm tasarım konularını listele"""
        topics = [
            "proje - Proje Amacı ve Özellikler",
            "mimari - Core vs Gameplay Ayrımı",
            "combat - Combat Core Modülleri",
            "stealth - Stealth Sistem Tasarımı",
            "multi-hit - Multi-Hit Sistem (Pompalı)",
            "friendly-fire - Team Sistemi",
            "data-driven - Data-Driven Felsefe",
            "recoil - Recoil Sistem",
            "progression - Progression Yapısı",
            "roadmap - Aşamalı Gelişim Planı",
            "prensipler - Tasarım Prensipleri",
            "durum - Şu Anki Durum"
        ]
        return topics
    
    def get_stats(self) -> Dict:
        """Veritabanı istatistikleri"""
        try:
            return {
                "total_documents": self.collection.count(),
                "collection_name": COLLECTION_NAME,
                "model": MODEL_NAME,
                "status": "ready"
            }
        except Exception as e:
            return {"status": "error", "message": str(e)}
    
    def search_code(self, query: str, language: str = "all", n_results: int = 5) -> List[Dict]:
        """
        C# ve GDScript kod dosyalarında semantik arama yap
        
        Args:
            query: Arama sorgusu (örn: "DamageSystem crit calculation")
            language: Dil filtresi ("cs", "gd", "all")
            n_results: Döndürülecek sonuç sayısı
            
        Returns:
            List of matching code files with metadata and confidence scores
        """
        embedding = self.get_embedding(query)
        if not embedding:
            return []
        
        try:
            # Tüm sonuçları al
            results = self.collection.query(
                query_embeddings=[embedding],
                n_results=n_results * 3  # Filtreleme için fazladan al
            )
            
            formatted_results = []
            for i in range(len(results['ids'][0])):
                file_type = results['metadatas'][0][i].get('type', '')
                
                # Dil filtreleme
                if language == "cs" and file_type != ".cs":
                    continue
                elif language == "gd" and file_type != ".gd":
                    continue
                elif language == "all" and file_type not in [".cs", ".gd"]:
                    continue
                
                # Calculate confidence score
                distance = results['distances'][0][i] if 'distances' in results else 0.5
                confidence = max(0, min(100, int((1.0 - distance) * 100)))
                
                if confidence >= 85:
                    confidence_emoji = "🟢"
                elif confidence >= 70:
                    confidence_emoji = "🟡"
                else:
                    confidence_emoji = "🔴"
                
                formatted_results.append({
                    "file": results['metadatas'][0][i]['name'],
                    "path": results['metadatas'][0][i]['path'],
                    "content": results['documents'][0][i],
                    "lines": results['metadatas'][0][i].get('lines', 0),
                    "type": file_type,
                    "relevance": 1.0 - distance if 'distances' in results else 0.0,
                    "confidence": confidence,
                    "confidence_emoji": confidence_emoji
                })
                
                if len(formatted_results) >= n_results:
                    break
            
            return formatted_results
        except Exception as e:
            self.log_error(f"Code search failed: {e}")
            return []
    
    def get_component(self, component_name: str) -> Optional[Dict]:
        """
        Belirli bir component'in kodunu getir
        
        Args:
            component_name: Component adı (örn: "DamageSystem", "CombatEntityNode")
            
        Returns:
            Component code and metadata
        """
        try:
            all_docs = self.collection.get()
            
            # Önce exact match dene
            for i, doc_id in enumerate(all_docs['ids']):
                filename = all_docs['metadatas'][i]['name']
                if component_name.lower() in filename.lower():
                    return {
                        "file": filename,
                        "path": all_docs['metadatas'][i]['path'],
                        "content": all_docs['documents'][i],
                        "lines": all_docs['metadatas'][i].get('lines', 0),
                        "type": all_docs['metadatas'][i].get('type', '')
                    }
            
            # Exact match yoksa semantik arama yap
            results = self.search_code(component_name, n_results=1)
            return results[0] if results else None
            
        except Exception as e:
            self.log_error(f"Get component failed: {e}")
            return None
    
    def list_bridge_components(self) -> List[Dict]:
        """Bridge layer component'lerini listele"""
        try:
            all_docs = self.collection.get()
            bridge_components = []
            
            # Bridge layer path'leri kontrol et
            bridge_keywords = ["Combat", "CombatEntityNode", "CombatSystemNode"]
            
            for i, doc_id in enumerate(all_docs['ids']):
                path = all_docs['metadatas'][i]['path']
                filename = all_docs['metadatas'][i]['name']
                file_type = all_docs['metadatas'][i].get('type', '')
                
                # Bridge layer dosyalarını bul
                if file_type == ".cs" and any(keyword in path or keyword in filename for keyword in bridge_keywords):
                    bridge_components.append({
                        "file": filename,
                        "path": path,
                        "lines": all_docs['metadatas'][i].get('lines', 0),
                        "type": file_type
                    })
            
            return sorted(bridge_components, key=lambda x: x['file'])
            
        except Exception as e:
            self.log_error(f"List bridge components failed: {e}")
            return []
    
    def log_error(self, message: str):
        """Log error to stderr"""
        print(json.dumps({"error": message}), file=sys.stderr, flush=True)
    
    def log_info(self, message: str):
        """Log info to stderr"""
        print(json.dumps({"info": message}), file=sys.stderr, flush=True)
    
    def handle_initialize(self, params: Dict) -> Dict:
        """Handle MCP initialize request"""
        return {
            "protocolVersion": MCP_VERSION,
            "capabilities": {
                "tools": {}
            },
            "serverInfo": {"name": "virabis-design", "version": "1.1.0"}
        }
    
    def handle_tools_list(self, params: Dict) -> Dict:
        """Handle tools/list request"""
        return {
            "tools": [
                {
                    "name": "search_design_docs",
                    "description": "Tasarım dokümanlarında semantik arama yap",
                    "inputSchema": {
                        "type": "object",
                        "properties": {
                            "query": {
                                "type": "string",
                                "description": "Arama sorgusu (örn: 'stealth sistem nasıl çalışır')"
                            },
                            "n_results": {
                                "type": "number",
                                "description": "Döndürülecek sonuç sayısı (varsayılan: 5)",
                                "default": 5
                            }
                        },
                        "required": ["query"]
                    }
                },
                {
                    "name": "get_design_section",
                    "description": "Belirli bir tasarım konusunu getir",
                    "inputSchema": {
                        "type": "object",
                        "properties": {
                            "topic": {
                                "type": "string",
                                "description": "Konu adı: proje, mimari, combat, stealth, multi-hit, friendly-fire, data-driven, recoil, progression, roadmap, prensipler, durum"
                            }
                        },
                        "required": ["topic"]
                    }
                },
                {
                    "name": "list_design_topics",
                    "description": "Tüm tasarım konularını listele",
                    "inputSchema": {
                        "type": "object",
                        "properties": {}
                    }
                },
                {
                    "name": "get_stats",
                    "description": "Veritabanı istatistiklerini getir",
                    "inputSchema": {
                        "type": "object",
                        "properties": {}
                    }
                },
                {
                    "name": "search_code",
                    "description": "C# ve GDScript kod dosyalarında semantik arama yap",
                    "inputSchema": {
                        "type": "object",
                        "properties": {
                            "query": {
                                "type": "string",
                                "description": "Arama sorgusu (örn: 'DamageSystem crit calculation')"
                            },
                            "language": {
                                "type": "string",
                                "description": "Dil filtresi: 'cs' (C#), 'gd' (GDScript), 'all' (varsayılan: all)",
                                "default": "all"
                            },
                            "n_results": {
                                "type": "number",
                                "description": "Döndürülecek sonuç sayısı (varsayılan: 5)",
                                "default": 5
                            }
                        },
                        "required": ["query"]
                    }
                },
                {
                    "name": "get_component",
                    "description": "Belirli bir component'in kodunu getir",
                    "inputSchema": {
                        "type": "object",
                        "properties": {
                            "component_name": {
                                "type": "string",
                                "description": "Component adı (örn: 'DamageSystem', 'CombatEntityNode', 'Entity')"
                            }
                        },
                        "required": ["component_name"]
                    }
                },
                {
                    "name": "list_bridge_components",
                    "description": "Godot bridge layer component'lerini listele",
                    "inputSchema": {
                        "type": "object",
                        "properties": {}
                    }
                }
            ]
        }
    
    def handle_tools_call(self, params: Dict) -> Dict:
        """Handle tools/call request"""
        tool_name = params.get("name")
        arguments = params.get("arguments", {})
        
        if tool_name == "search_design_docs":
            query = arguments.get("query", "")
            n_results = arguments.get("n_results", 5)
            results = self.search_design_docs(query, n_results)
            
            content_text = f"🔍 Arama: '{query}'\n\n"
            for i, res in enumerate(results, 1):
                content_text += f"{i}. 📄 {res['file']} {res['confidence_emoji']} %{res['confidence']}\n"
                content_text += f"   📍 {res['path']}\n"
                content_text += f"   📝 {res['content'][:200]}...\n\n"
            
            return {"content": [{"type": "text", "text": content_text}]}
        
        elif tool_name == "get_design_section":
            topic = arguments.get("topic", "")
            result = self.get_design_section(topic)
            
            if result:
                content_text = f"📄 {result['file']}\n📍 {result['path']}\n📊 {result.get('lines', 0)} satır\n\n{result['content']}"
                return {"content": [{"type": "text", "text": content_text}]}
            else:
                return {"content": [{"type": "text", "text": f"❌ '{topic}' konusu bulunamadı"}]}
        
        elif tool_name == "list_design_topics":
            topics = self.list_design_topics()
            content_text = "📚 Tasarım Konuları:\n\n" + "\n".join([f"• {t}" for t in topics])
            return {"content": [{"type": "text", "text": content_text}]}
        
        elif tool_name == "get_stats":
            stats = self.get_stats()
            content_text = f"📊 Veritabanı İstatistikleri:\n\n• Toplam: {stats.get('total_documents', 0)}\n• Collection: {stats.get('collection_name', 'N/A')}\n• Model: {stats.get('model', 'N/A')}\n• Durum: {stats.get('status', 'N/A')}"
            return {"content": [{"type": "text", "text": content_text}]}
        
        elif tool_name == "search_code":
            query = arguments.get("query", "")
            language = arguments.get("language", "all")
            n_results = arguments.get("n_results", 5)
            results = self.search_code(query, language, n_results)
            
            lang_emoji = {"cs": "🔷", "gd": "🟢", "all": "💻"}
            content_text = f"{lang_emoji.get(language, '💻')} Kod Araması: '{query}' (Dil: {language})\n\n"
            
            if results:
                for i, res in enumerate(results, 1):
                    content_text += f"{i}. 📄 {res['file']} ({res['lines']} satır) {res['confidence_emoji']} %{res['confidence']}\n"
                    content_text += f"   📍 {res['path']}\n"
                    content_text += f"   📝 {res['content'][:300]}...\n\n"
            else:
                content_text += "❌ Sonuç bulunamadı\n"
            
            return {"content": [{"type": "text", "text": content_text}]}
        
        elif tool_name == "get_component":
            component_name = arguments.get("component_name", "")
            result = self.get_component(component_name)
            
            if result:
                content_text = f"📄 {result['file']}\n📍 {result['path']}\n📊 {result.get('lines', 0)} satır\n🔷 {result.get('type', 'N/A')}\n\n```{result.get('type', '').replace('.', '')}\n{result['content']}\n```"
                return {"content": [{"type": "text", "text": content_text}]}
            else:
                return {"content": [{"type": "text", "text": f"❌ '{component_name}' bulunamadı"}]}
        
        elif tool_name == "list_bridge_components":
            components = self.list_bridge_components()
            content_text = "🌉 Bridge Layer Components:\n\n"
            
            if components:
                for comp in components:
                    content_text += f"• {comp['file']} ({comp['lines']} satır)\n  📍 {comp['path']}\n\n"
            else:
                content_text += "❌ Bridge component bulunamadı\n"
            
            return {"content": [{"type": "text", "text": content_text}]}
        
        else:
            return {"content": [{"type": "text", "text": f"❌ Bilinmeyen tool: {tool_name}"}]}
    
    def handle_request(self, request: Dict) -> Dict:
        """Handle MCP JSON-RPC request"""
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
                return {
                    "jsonrpc": "2.0",
                    "id": request_id,
                    "error": {
                        "code": -32601,
                        "message": f"Method not found: {method}"
                    }
                }
            
            return {
                "jsonrpc": "2.0",
                "id": request_id,
                "result": result
            }
        
        except Exception as e:
            self.log_error(f"Error handling {method}: {e}")
            return {
                "jsonrpc": "2.0",
                "id": request_id,
                "error": {
                    "code": -32603,
                    "message": f"Internal error: {str(e)}"
                }
            }

def main():
    """MCP Server main loop - JSON-RPC 2.0 over stdio"""
    # UTF-8 encoding'i zorla
    import sys
    import io
    
    # Stdin ve stdout'u UTF-8 ile yeniden aç
    sys.stdin = io.TextIOWrapper(sys.stdin.buffer, encoding='utf-8')
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', line_buffering=True)
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', line_buffering=True)
    
    server = VirabisDesignServer()
    server.log_info("Virabis MCP Server v1.1.0 started (Confidence Score Enabled)")
    
    # MCP protocol: read JSON-RPC requests from stdin, write responses to stdout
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
            error_response = {
                "jsonrpc": "2.0",
                "id": None,
                "error": {
                    "code": -32700,
                    "message": f"Parse error: {str(e)}"
                }
            }
            print(json.dumps(error_response, ensure_ascii=False), flush=True)
        
        except Exception as e:
            server.log_error(f"Server error: {e}")
            error_response = {
                "jsonrpc": "2.0",
                "id": None,
                "error": {
                    "code": -32603,
                    "message": f"Internal error: {str(e)}"
                }
            }
            print(json.dumps(error_response, ensure_ascii=False), flush=True)

if __name__ == "__main__":
    main()
