# Katkıda Bulunma Rehberi

Virabis Design MCP Server projesine katkıda bulunmak istediğiniz için teşekkürler! Bu rehber, katkı sürecini kolaylaştırmak için hazırlanmıştır.

---

## 📋 İçindekiler

- [Geliştirme Ortamı](#-geliştirme-ortamı)
- [Kod Standartları](#-kod-standartları)
- [Commit Mesajları](#-commit-mesajları)
- [Pull Request Süreci](#-pull-request-süreci)
- [Test Yazma](#-test-yazma)
- [Dokümantasyon](#-dokümantasyon)

---

## 🛠️ Geliştirme Ortamı

### 1. Projeyi Fork ve Clone Edin

```bash
# Fork yapın (GitHub'da)
# Clone edin
git clone https://github.com/yourusername/virabis-design-mcp.git
cd virabis-design-mcp/mcp_office
```

### 2. Virtual Environment Oluşturun

```bash
# Virtual environment oluştur
python -m venv venv

# Aktif et (Windows)
venv\Scripts\activate

# Aktif et (Linux/Mac)
source venv/bin/activate
```

### 3. Bağımlılıkları Yükleyin

```bash
pip install -r requirements.txt
pip install -r requirements-dev.txt  # Geliştirme bağımlılıkları
```

### 4. Veritabanını İndexleyin

```bash
python vector_indexer.py
```

---

## 📝 Kod Standartları

### Python Style Guide

- **PEP 8** standartlarına uyun
- **Type hints** kullanın
- **Docstrings** yazın (Google style)

**Örnek:**

```python
def search_design_docs(self, query: str, n_results: int = 5) -> List[Dict]:
    """
    Tasarım dokümanlarında semantik arama yap.
    
    Args:
        query: Arama sorgusu (örn: "stealth sistem nasıl çalışır")
        n_results: Döndürülecek sonuç sayısı (varsayılan: 5)
        
    Returns:
        List of matching documents with metadata
        
    Raises:
        ValueError: Query çok uzunsa
    """
    if len(query) > 1000:
        raise ValueError("Query too long")
    
    # Implementation...
```

### Linting

```bash
# Black (code formatter)
black virabis_mcp_server.py

# Flake8 (linter)
flake8 virabis_mcp_server.py

# MyPy (type checker)
mypy virabis_mcp_server.py
```

---

## 💬 Commit Mesajları

### Format

```
<type>(<scope>): <subject>

<body>

<footer>
```

### Type

- `feat`: Yeni özellik
- `fix`: Bug fix
- `docs`: Dokümantasyon değişikliği
- `style`: Kod formatı (logic değişikliği yok)
- `refactor`: Refactoring
- `test`: Test ekleme/düzenleme
- `chore`: Build/tool değişiklikleri

### Örnekler

```bash
# Yeni özellik
git commit -m "feat(search): add hybrid search support"

# Bug fix
git commit -m "fix(embedding): handle empty query gracefully"

# Dokümantasyon
git commit -m "docs(readme): update installation instructions"

# Refactoring
git commit -m "refactor(server): extract tool handlers to separate methods"
```

---

## 🔄 Pull Request Süreci

### 1. Feature Branch Oluşturun

```bash
git checkout -b feature/amazing-feature
```

### 2. Değişikliklerinizi Yapın

- Kod yazın
- Test ekleyin
- Dokümantasyon güncelleyin

### 3. Test Edin

```bash
# Tüm testleri çalıştır
python -m pytest tests/

# Linting
black . && flake8 . && mypy .
```

### 4. Commit ve Push

```bash
git add .
git commit -m "feat(search): add hybrid search support"
git push origin feature/amazing-feature
```

### 5. Pull Request Açın

- GitHub'da Pull Request açın
- Açıklayıcı başlık ve açıklama yazın
- İlgili issue'ları referans edin (#123)

### PR Template

```markdown
## Değişiklik Özeti
<!-- Ne değişti? -->

## Motivasyon
<!-- Neden bu değişiklik gerekli? -->

## Test Edildi mi?
- [ ] Unit testler eklendi
- [ ] Integration testler eklendi
- [ ] Manuel test yapıldı

## Checklist
- [ ] Kod PEP 8'e uygun
- [ ] Docstrings eklendi
- [ ] Testler geçiyor
- [ ] Dokümantasyon güncellendi
```

---

## 🧪 Test Yazma

### Unit Test Örneği

```python
# tests/test_search.py
import pytest
from virabis_mcp_server import VirabisDesignServer

def test_search_design_docs():
    """Test semantic search functionality"""
    server = VirabisDesignServer()
    
    # Test valid query
    results = server.search_design_docs("combat system", n_results=5)
    
    assert len(results) <= 5
    assert all("file" in r for r in results)
    assert all("content" in r for r in results)
    
def test_search_empty_query():
    """Test empty query handling"""
    server = VirabisDesignServer()
    
    results = server.search_design_docs("", n_results=5)
    
    assert results == []

def test_search_long_query():
    """Test query length limit"""
    server = VirabisDesignServer()
    
    with pytest.raises(ValueError):
        server.search_design_docs("x" * 1001, n_results=5)
```

### Integration Test Örneği

```python
# tests/test_mcp_protocol.py
import subprocess
import json

def test_mcp_initialize():
    """Test MCP initialize handshake"""
    # Start server
    process = subprocess.Popen(
        ["python", "virabis_mcp_server.py"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )
    
    # Send initialize request
    request = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "initialize",
        "params": {}
    }
    
    process.stdin.write(json.dumps(request).encode() + b"\n")
    process.stdin.flush()
    
    # Read response
    response = json.loads(process.stdout.readline())
    
    assert response["jsonrpc"] == "2.0"
    assert response["id"] == 1
    assert "result" in response
    assert response["result"]["protocolVersion"] == "2024-11-05"
    
    process.terminate()
```

### Test Çalıştırma

```bash
# Tüm testler
pytest tests/

# Belirli bir test
pytest tests/test_search.py::test_search_design_docs

# Coverage ile
pytest --cov=. tests/
```

---

## 📚 Dokümantasyon

### Docstring Formatı (Google Style)

```python
def search_code(self, query: str, language: str = "all", n_results: int = 5) -> List[Dict]:
    """
    C# ve GDScript kod dosyalarında semantik arama yap.
    
    Bu fonksiyon, verilen sorguyu embedding'e çevirir ve ChromaDB'de
    semantik arama yapar. Sonuçlar dil filtresine göre filtrelenir.
    
    Args:
        query: Arama sorgusu (örn: "DamageSystem crit calculation")
        language: Dil filtresi ("cs", "gd", "all"). Varsayılan: "all"
        n_results: Döndürülecek sonuç sayısı. Varsayılan: 5
        
    Returns:
        List of matching code files with metadata:
            - file: Dosya adı
            - path: Tam dosya yolu
            - content: Dosya içeriği
            - lines: Satır sayısı
            - type: Dosya tipi (.cs veya .gd)
            - relevance: İlgililik skoru (0-1)
            
    Raises:
        ValueError: Query çok uzunsa (>1000 karakter)
        
    Examples:
        >>> server = VirabisDesignServer()
        >>> results = server.search_code("DamageSystem", language="cs")
        >>> print(results[0]["file"])
        'DamageSystem.cs'
        
    Note:
        Dil filtresi "all" ise sadece .cs ve .gd dosyaları döndürülür.
        Diğer dosya tipleri (.md, .json, vb.) filtrelenir.
    """
```

### README Güncelleme

Yeni özellik eklerseniz:

1. `README.md` - Ana README'yi güncelleyin
2. `docs/README.md` - Detaylı dokümantasyonu güncelleyin
3. `docs/QUICKSTART.md` - Gerekirse hızlı başlangıç rehberini güncelleyin
4. `docs/ARCHITECTURE.md` - Mimari değişiklikler varsa güncelleyin

---

## 🎯 Katkı Alanları

### Yüksek Öncelikli

- [ ] Unit test coverage artırma (hedef: %90+)
- [ ] Integration testler ekleme
- [ ] Performance optimizasyonları
- [ ] Error handling iyileştirmeleri

### Orta Öncelikli

- [ ] Hybrid search implementasyonu
- [ ] Query expansion
- [ ] Result re-ranking
- [ ] Embedding cache

### Düşük Öncelikli

- [ ] Streaming responses
- [ ] Multi-language support (daha fazla dil)
- [ ] Advanced filtering
- [ ] Monitoring/logging

---

## 🐛 Bug Raporu

Bug bulduysanız:

1. **Issue açın** - GitHub'da yeni issue oluşturun
2. **Başlık** - Açıklayıcı başlık yazın
3. **Açıklama** - Bug'ı detaylı açıklayın
4. **Repro Steps** - Nasıl reproduce edilir?
5. **Beklenen Davranış** - Ne olması gerekiyordu?
6. **Gerçek Davranış** - Ne oldu?
7. **Ortam** - Python versiyonu, OS, vb.

**Template:**

```markdown
## Bug Açıklaması
<!-- Bug'ı kısaca açıklayın -->

## Reproduce Adımları
1. Server'ı başlat
2. search_design_docs("...") çağır
3. Hata oluşur

## Beklenen Davranış
<!-- Ne olması gerekiyordu? -->

## Gerçek Davranış
<!-- Ne oldu? -->

## Ortam
- Python: 3.11
- OS: Windows 11
- ChromaDB: 0.4.0
- Ollama: 0.1.0

## Ek Bilgi
<!-- Log'lar, screenshot'lar, vb. -->
```

---

## 💡 Feature İsteği

Yeni özellik önerisi:

1. **Issue açın** - "Feature Request" etiketi ile
2. **Başlık** - Özelliği özetleyin
3. **Motivasyon** - Neden gerekli?
4. **Çözüm Önerisi** - Nasıl implement edilebilir?
5. **Alternatifler** - Başka çözümler var mı?

**Template:**

```markdown
## Özellik Açıklaması
<!-- Özelliği kısaca açıklayın -->

## Motivasyon
<!-- Neden bu özellik gerekli? Hangi problemi çözüyor? -->

## Önerilen Çözüm
<!-- Nasıl implement edilebilir? -->

## Alternatifler
<!-- Başka çözüm yolları var mı? -->

## Ek Bilgi
<!-- Mockup'lar, örnekler, vb. -->
```

---

## 📞 İletişim

- **GitHub Issues:** Bug raporu ve feature request
- **Pull Requests:** Kod katkıları
- **Discussions:** Genel tartışmalar

---

## 🙏 Teşekkürler

Katkılarınız için teşekkür ederiz! Her katkı, projeyi daha iyi hale getirir.

---

**Son Güncelleme:** 26 Şubat 2026
