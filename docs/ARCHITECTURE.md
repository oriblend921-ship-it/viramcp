# Virabis Design MCP Server - Mimari Dokümantasyon

Bu doküman, Virabis Design MCP Server'ın teknik mimarisini, tasarım kararlarını ve implementasyon detaylarını açıklar.

---

## 📐 Mimari Genel Bakış

### Katmanlı Mimari

```
┌─────────────────────────────────────────────────────────────┐
│                    Application Layer                        │
│                  (Kiro IDE / MCP Client)                    │
└────────────────────┬────────────────────────────────────────┘
                     │ MCP Protocol (JSON-RPC 2.0)
                     │ Transport: stdio
                     ▼
┌─────────────────────────────────────────────────────────────┐
│                   Protocol Layer                            │
│              (MCP Request/Response Handler)                 │
│                                                             │
│  • initialize                                               │
│  • tools/list                                               │
│  • tools/call                                               │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│                   Business Logic Layer                      │
│              (VirabisDesignServer Class)                    │
│                                                             │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  Tool Implementations:                               │  │
│  │  • search_design_docs()                              │  │
│  │  • get_design_section()                              │  │
│  │  • list_design_topics()                              │  │
│  │  • search_code()                                     │  │
│  │  • get_component()                                   │  │
│  │  • list_bridge_components()                          │  │
│  │  • get_stats()                                       │  │
│  └──────────────────────────────────────────────────────┘  │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│                   Data Access Layer                         │
│                                                             │
│  ┌──────────────────┐         ┌──────────────────┐        │
│  │   ChromaDB       │         │     Ollama       │        │
│  │   Client         │         │     Client       │        │
│  └──────────────────┘         └──────────────────┘        │
└────────────────────┬────────────────┬────────────────────────┘
                     │                │
                     ▼                ▼
┌──────────────────────────┐  ┌──────────────────────────┐
│   ChromaDB Storage       │  │   Ollama Runtime         │
│   (atlas_vector_db/)     │  │   (BGE-M3 Model)         │
└──────────────────────────┘  └──────────────────────────┘
```

---

## 🔧 Bileşenler

### 1. Protocol Layer

**Sorumluluk:** MCP Protocol implementasyonu

**Sınıflar:**
- `VirabisDesignServer.handle_request()` - JSON-RPC router
- `VirabisDesignServer.handle_initialize()` - Handshake
- `VirabisDesignServer.handle_tools_list()` - Tool discovery
- `VirabisDesignServer.handle_tools_call()` - Tool execution

**Protokol Akışı:**

```
Client                          Server
  │                               │
  ├─── initialize ───────────────>│
  │<──── capabilities ────────────┤
  │                               │
  ├─── tools/list ───────────────>│
  │<──── tool schemas ────────────┤
  │                               │
  ├─── tools/call ───────────────>│
  │      (search_design_docs)     │
  │<──── result ──────────────────┤
  │                               │
```

**JSON-RPC Format:**

```json
// Request
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "search_design_docs",
    "arguments": {
      "query": "stealth sistem",
      "n_results": 5
    }
  }
}

// Response
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "content": [
      {
        "type": "text",
        "text": "..."
      }
    ]
  }
}
```

---

### 2. Business Logic Layer

**Sorumluluk:** Tool implementasyonları ve iş mantığı

**Ana Sınıf:** `VirabisDesignServer`

**Tool Kategorileri:**

#### A. Design Document Tools

```python
def search_design_docs(query: str, n_results: int) -> List[Dict]:
    """
    Semantik arama pipeline:
    1. Query → Embedding (BGE-M3)
    2. Embedding → ChromaDB search
    3. Results → Format & return
    """
    
def get_design_section(topic: str) -> Optional[Dict]:
    """
    Direct retrieval pipeline:
    1. Topic → Filename mapping
    2. Filename → ChromaDB lookup
    3. Document → Return
    """
    
def list_design_topics() -> List[str]:
    """
    Static topic list (hardcoded)
    """
```

#### B. Code Search Tools

```python
def search_code(query: str, language: str, n_results: int) -> List[Dict]:
    """
    Code search pipeline:
    1. Query → Embedding
    2. Embedding → ChromaDB search
    3. Results → Language filter
    4. Filtered results → Format & return
    """
    
def get_component(component_name: str) -> Optional[Dict]:
    """
    Component retrieval pipeline:
    1. Component name → Exact match search
    2. If not found → Semantic search
    3. Result → Return
    """
    
def list_bridge_components() -> List[Dict]:
    """
    Bridge component discovery:
    1. Get all documents
    2. Filter by path/filename keywords
    3. Sort & return
    """
```

#### C. Utility Tools

```python
def get_stats() -> Dict:
    """
    Database statistics:
    1. ChromaDB.count()
    2. Metadata → Format
    3. Return stats
    """
```

---

### 3. Data Access Layer

**Sorumluluk:** Veritabanı ve AI model erişimi

#### ChromaDB Client

```python
class VirabisDesignServer:
    def __init__(self):
        self.client = chromadb.PersistentClient(
            path=str(DB_PATH)
        )
        self.collection = self.client.get_collection(
            COLLECTION_NAME
        )
```

**Collection Schema:**

```python
{
  "ids": ["C:/virabis/ozy_office/design/combat.md"],
  "documents": ["# Combat System\n\n..."],
  "metadatas": [{
    "path": "C:/virabis/ozy_office/design/combat.md",
    "name": "combat.md",
    "lines": 150,
    "size": 4500,
    "type": ".md"
  }],
  "embeddings": [[0.123, -0.456, ...]]  # 1024-dim vector
}
```

#### Ollama Client

```python
def get_embedding(text: str) -> List[float]:
    """
    Ollama API call:
    1. Text → Ollama embeddings endpoint
    2. BGE-M3 model inference
    3. 1024-dim vector → Return
    """
    response = ollama.embeddings(
        model=MODEL_NAME,
        prompt=text
    )
    return response["embedding"]
```

---

## 🔄 Veri Akışı

### Semantik Arama Akışı

```
User Query: "stealth sistem nasıl çalışır?"
    │
    ▼
┌─────────────────────────────────────────┐
│ 1. MCP Client (Kiro)                    │
│    tools/call(search_design_docs)       │
└────────────────┬────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────┐
│ 2. MCP Server                           │
│    handle_tools_call()                  │
└────────────────┬────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────┐
│ 3. Business Logic                       │
│    search_design_docs()                 │
└────────────────┬────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────┐
│ 4. Embedding Generation                 │
│    get_embedding("stealth sistem...")   │
│    → Ollama API call                    │
│    → BGE-M3 inference                   │
│    → [0.123, -0.456, ...] (1024-dim)    │
└────────────────┬────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────┐
│ 5. Vector Search                        │
│    ChromaDB.query(                      │
│      query_embeddings=[embedding],      │
│      n_results=5                        │
│    )                                    │
│    → Cosine similarity search           │
│    → Top-5 documents                    │
└────────────────┬────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────┐
│ 6. Result Formatting                    │
│    Format as MCP response               │
│    → JSON with text content             │
└────────────────┬────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────┐
│ 7. MCP Client (Kiro)                    │
│    Display results to user              │
└─────────────────────────────────────────┘
```

**Performans:**
- Embedding generation: ~100ms (CPU)
- ChromaDB search: ~50ms (220 docs)
- Result formatting: ~10ms
- **Total: ~160ms**

---

## 🎯 Tasarım Kararları

### 1. Neden ChromaDB?

**Alternatifler:** Pinecone, Weaviate, Qdrant, FAISS

**ChromaDB Seçildi Çünkü:**
- ✅ Python-native (kolay entegrasyon)
- ✅ Persistent storage (disk'e kaydeder)
- ✅ Metadata filtering (dosya tipi, path, vb.)
- ✅ Lokal çalışır (internet gerekmez)
- ✅ Kolay kurulum (pip install)
- ✅ Küçük veri setleri için optimize (< 1M doküman)

**Trade-offs:**
- ❌ Büyük veri setlerinde yavaş (> 1M doküman)
- ❌ Distributed deployment yok
- ❌ Advanced filtering sınırlı

---

### 2. Neden BGE-M3?

**Alternatifler:** OpenAI embeddings, Sentence-BERT, E5

**BGE-M3 Seçildi Çünkü:**
- ✅ Çoklu dil desteği (Türkçe + İngilizce)
- ✅ MTEB benchmark'ta top-tier
- ✅ Lokal çalışır (Ollama ile)
- ✅ 1024-dim (yüksek doğruluk)
- ✅ Ücretsiz ve açık kaynak

**Trade-offs:**
- ❌ Büyük model (1.2 GB)
- ❌ CPU'da yavaş (~100ms per embedding)
- ❌ GPU gerektirir (hızlı inference için)

---

### 3. Neden MCP Protocol?

**Alternatifler:** REST API, gRPC, WebSocket

**MCP Seçildi Çünkü:**
- ✅ Anthropic standardı (Claude, Kiro desteği)
- ✅ Tool-based architecture (kolay genişletme)
- ✅ Stdio transport (basit deployment)
- ✅ JSON-RPC 2.0 (standart protokol)
- ✅ Streaming support (gelecek için)

**Trade-offs:**
- ❌ Yeni protokol (az dokümantasyon)
- ❌ Stdio sınırlamaları (binary data zor)
- ❌ Debugging zor (stdin/stdout)

---

### 4. Neden Stdio Transport?

**Alternatifler:** HTTP, WebSocket, gRPC

**Stdio Seçildi Çünkü:**
- ✅ MCP standardı (Anthropic önerisi)
- ✅ Basit deployment (subprocess)
- ✅ Güvenli (network exposure yok)
- ✅ Kiro IDE native desteği

**Trade-offs:**
- ❌ Debugging zor
- ❌ Binary data sınırlı
- ❌ Remote access yok

---

## 🔐 Güvenlik

### 1. Input Validation

```python
def search_design_docs(query: str, n_results: int):
    # Query length limit
    if len(query) > 1000:
        raise ValueError("Query too long")
    
    # n_results limit
    if n_results > 100:
        n_results = 100
```

### 2. Path Traversal Prevention

```python
def get_design_section(topic: str):
    # Whitelist approach
    topic_map = {
        "combat": "03_COMBAT_CORE_MODULLER.md",
        # ...
    }
    
    # Only allow whitelisted topics
    filename = topic_map.get(topic.lower())
```

### 3. Error Handling

```python
try:
    result = self.search_design_docs(query)
except Exception as e:
    self.log_error(f"Search failed: {e}")
    return []  # Graceful degradation
```

---

## 📊 Performans Optimizasyonları

### 1. Embedding Cache (Gelecek)

```python
# TODO: Implement embedding cache
embedding_cache = {}

def get_embedding(text: str):
    cache_key = hash(text)
    if cache_key in embedding_cache:
        return embedding_cache[cache_key]
    
    embedding = ollama.embeddings(...)
    embedding_cache[cache_key] = embedding
    return embedding
```

### 2. Batch Processing (Gelecek)

```python
# TODO: Implement batch embedding
def get_embeddings_batch(texts: List[str]):
    # Single API call for multiple texts
    return ollama.embeddings_batch(texts)
```

### 3. Result Caching (Gelecek)

```python
# TODO: Implement result cache
from functools import lru_cache

@lru_cache(maxsize=100)
def search_design_docs(query: str, n_results: int):
    # Cache top-100 queries
    ...
```

---

## 🧪 Test Stratejisi

### Unit Tests (Gelecek)

```python
def test_search_design_docs():
    server = VirabisDesignServer()
    results = server.search_design_docs("combat", n_results=5)
    
    assert len(results) <= 5
    assert all("file" in r for r in results)
    assert all("content" in r for r in results)
```

### Integration Tests (Gelecek)

```python
def test_mcp_protocol():
    # Start server
    process = subprocess.Popen(...)
    
    # Send initialize
    request = {"jsonrpc": "2.0", "method": "initialize", ...}
    response = send_request(process, request)
    
    assert response["result"]["protocolVersion"] == "2024-11-05"
```

### Performance Tests (Gelecek)

```python
def test_search_performance():
    server = VirabisDesignServer()
    
    start = time.time()
    results = server.search_design_docs("combat", n_results=5)
    duration = time.time() - start
    
    assert duration < 0.5  # < 500ms
```

---

## 🔮 Gelecek Geliştirmeler

### 1. Hybrid Search

```python
# Semantic + Keyword search
def hybrid_search(query: str):
    semantic_results = chromadb_search(query)
    keyword_results = bm25_search(query)
    
    # Combine with RRF (Reciprocal Rank Fusion)
    return combine_results(semantic_results, keyword_results)
```

### 2. Query Expansion

```python
# Expand query with synonyms
def expand_query(query: str):
    synonyms = get_synonyms(query)
    expanded = f"{query} {' '.join(synonyms)}"
    return search(expanded)
```

### 3. Re-ranking

```python
# Re-rank results with cross-encoder
def rerank_results(query: str, results: List[Dict]):
    scores = cross_encoder.predict([(query, r["content"]) for r in results])
    return sorted(zip(results, scores), key=lambda x: x[1], reverse=True)
```

### 4. Streaming Responses

```python
# Stream results as they arrive
async def search_design_docs_stream(query: str):
    async for result in chromadb_search_stream(query):
        yield format_result(result)
```

---

## 📚 Referanslar

- [MCP Protocol Spec](https://modelcontextprotocol.io/)
- [ChromaDB Architecture](https://docs.trychroma.com/architecture)
- [BGE-M3 Paper](https://arxiv.org/abs/2402.03216)
- [JSON-RPC 2.0 Spec](https://www.jsonrpc.org/specification)

---

**Son Güncelleme:** 26 Şubat 2026  
**Versiyon:** 1.0.0
