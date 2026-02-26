# Kurulum Rehberi

Bu rehber, Virabis Design MCP Server'ı sıfırdan kurmanız için adım adım talimatlar içerir.

---

## 📋 Gereksinimler

### Yazılım Gereksinimleri

- **Python 3.8 veya üzeri**
- **Ollama** (BGE-M3 modeli için)
- **Git** (opsiyonel, indirme için)

### Donanım Önerileri

- **RAM:** 4 GB minimum, 8 GB önerilen
- **Disk:** 2 GB boş alan (model + veritabanı için)
- **CPU:** Modern çok çekirdekli işlemci (embedding için)
- **GPU:** Opsiyonel (hızlandırma için)

---

## 🚀 Kurulum Adımları

### 1. Projeyi İndirin

**Git ile:**
```bash
git clone https://github.com/yourusername/virabis-design-mcp.git
cd virabis-design-mcp
```

**Manuel indirme:**
1. [Releases](https://github.com/yourusername/virabis-design-mcp/releases) sayfasından son sürümü indirin
2. ZIP dosyasını çıkarın
3. Terminal'de klasöre gidin

---

### 2. Python Bağımlılıklarını Yükleyin

```bash
# Virtual environment oluşturun (önerilen)
python -m venv venv

# Aktif edin
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Bağımlılıkları yükleyin
pip install -r requirements.txt
```

**Bağımlılıklar:**
- `chromadb>=0.4.0` - Vector database
- `ollama>=0.1.0` - Ollama client
- `tqdm>=4.65.0` - Progress bar

---

### 3. Ollama'yı Kurun

#### Windows

1. [Ollama'yı indirin](https://ollama.ai/download)
2. Kurulum dosyasını çalıştırın
3. Kurulum tamamlandığında Ollama otomatik başlar

#### Linux

```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

#### macOS

```bash
brew install ollama
```

#### Ollama Servisini Başlatın

```bash
# Servis otomatik başlar, manuel başlatmak için:
ollama serve
```

---

### 4. BGE-M3 Modelini Yükleyin

```bash
ollama pull bge-m3
```

**Beklenen çıktı:**
```
pulling manifest
pulling 8934d96d3f08... 100% ▕████████████████▏ 1.2 GB
pulling 8c17c2ebb0ea... 100% ▕████████████████▏ 7.0 KB
pulling 7c23fb36d801... 100% ▕████████████████▏ 4.8 KB
pulling 2e0493f67d0c... 100% ▕████████████████▏   59 B
pulling fa8235e5b48f... 100% ▕████████████████▏  491 B
verifying sha256 digest
writing manifest
removing any unused layers
success
```

**Model kontrolü:**
```bash
ollama list
```

`bge-m3` modelini görmelisiniz.

---

### 5. Konfigürasyonu Düzenleyin

#### A. Veritabanı Yolu

`virabis_mcp_server.py` dosyasını açın ve `DB_PATH` değişkenini düzenleyin:

```python
# Varsayılan (proje klasöründe)
DB_PATH = Path("./atlas_vector_db")

# veya tam yol
DB_PATH = Path("/path/to/your/database")
```

#### B. İndexlenecek Klasörler

`vector_indexer.py` dosyasını açın ve `PROJECT_PATHS` değişkenini düzenleyin:

```python
PROJECT_PATHS = [
    Path("/path/to/your/project/docs"),      # Dokümanlar
    Path("/path/to/your/project/code"),      # Kod dosyaları
    Path("/path/to/your/project/design"),    # Tasarım dokümanları
]
```

**Desteklenen dosya tipleri:**
- `.md` - Markdown
- `.txt` - Text
- `.cs` - C#
- `.gd` - GDScript
- `.json` - JSON
- `.cfg` - Config
- `.tscn` - Godot Scene
- `.tres` - Godot Resource

---

### 6. Veritabanını İndexleyin

```bash
python vector_indexer.py
```

**Beklenen çıktı:**
```
==================================================
[VIRABIS ATLAS] Hafıza İndeksleme Sistemi
==================================================
[OK] Atlas Veritabanı Hazır: ./atlas_vector_db
[MODEL] Model: bge-m3
[PATHS] Hedef Klasörler:
   - /path/to/your/project/docs
   - /path/to/your/project/code
--------------------------------------------------
[STATS] Mevcut Kayıt: 0

[START] 150 dosya analiz ediliyor...

İndexleniyor: 100%|████████████| 150/150 [00:45<00:00,  3.33it/s]

==================================================
[COMPLETE] İndexleme Tamamlandı!
[OK] Başarılı: 145 dosya
[WARNING] Hatalı: 5 dosya
[DB] Veritabanı: ./atlas_vector_db
[STATS] Toplam: 145 kayıt
==================================================
```

**Not:** İlk indexleme 1-5 dakika sürebilir (dosya sayısına bağlı).

---

### 7. Server'ı Test Edin

```bash
python virabis_mcp_server.py
```

Server başladığında stdin'den komut bekler. Test için:

```json
{"jsonrpc":"2.0","id":1,"method":"initialize","params":{}}
```

**Beklenen yanıt:**
```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "protocolVersion": "2024-11-05",
    "capabilities": {"tools": {}},
    "serverInfo": {"name": "virabis-design", "version": "1.0.0"}
  }
}
```

Ctrl+C ile çıkın.

---

## 🔗 Kiro IDE Entegrasyonu

### 1. MCP Konfigürasyonu

`.kiro/settings/mcp.json` dosyasını oluşturun veya düzenleyin:

```json
{
  "mcpServers": {
    "virabis-design": {
      "command": "python",
      "args": ["/absolute/path/to/virabis-design-mcp/virabis_mcp_server.py"],
      "env": {
        "PYTHONIOENCODING": "utf-8"
      },
      "disabled": false,
      "autoApprove": [
        "search_design_docs",
        "get_design_section",
        "list_design_topics",
        "get_stats"
      ]
    }
  }
}
```

**Önemli:**
- `args` içindeki yolu **mutlak yol** olarak verin
- Windows'ta: `C:/path/to/virabis-design-mcp/virabis_mcp_server.py`
- Linux/Mac: `/home/user/virabis-design-mcp/virabis_mcp_server.py`

### 2. Kiro IDE'yi Yeniden Başlatın

MCP server otomatik olarak başlayacaktır.

### 3. Durum Kontrolü

Kiro IDE'de:
1. MCP Server panelini açın
2. `virabis-design` server'ının "running" durumda olduğunu kontrol edin

---

## ✅ Kurulum Doğrulama

Tüm adımları tamamladıktan sonra:

```bash
# 1. Python bağımlılıkları
python -c "import chromadb, ollama; print('✅ Bağımlılıklar OK')"

# 2. Ollama servisi
ollama list | grep bge-m3 && echo "✅ Ollama OK"

# 3. Veritabanı
python -c "import chromadb; c=chromadb.PersistentClient(path='./atlas_vector_db'); print(f'✅ DB OK ({c.get_collection(\"virabis_memory\").count()} doküman)')"
```

Hepsi ✅ ise kurulum başarılı!

---

## 🐛 Sorun Giderme

### Python bulunamadı

```bash
# Python versiyonunu kontrol edin
python --version
# veya
python3 --version

# Python 3.8+ gerekli
```

### Ollama başlamıyor

```bash
# Servis durumunu kontrol edin
ollama ps

# Manuel başlatın
ollama serve
```

### Bağımlılık hatası

```bash
# Pip'i güncelleyin
pip install --upgrade pip

# Bağımlılıkları yeniden yükleyin
pip install --force-reinstall -r requirements.txt
```

### Veritabanı oluşturulamıyor

```bash
# Klasör izinlerini kontrol edin
ls -la atlas_vector_db/

# Klasörü manuel oluşturun
mkdir -p atlas_vector_db
```

### Encoding hatası (Windows)

```bash
# PowerShell'de UTF-8 encoding'i ayarlayın
$env:PYTHONIOENCODING="utf-8"
$env:PYTHONUTF8="1"

# Sonra tekrar deneyin
python vector_indexer.py
```

---

## 🔄 Güncelleme

Yeni sürüme güncellemek için:

```bash
# Git ile
git pull origin main

# Bağımlılıkları güncelleyin
pip install --upgrade -r requirements.txt

# Veritabanını yeniden indexleyin (opsiyonel)
python vector_indexer.py
```

---

## 🗑️ Kaldırma

Projeyi tamamen kaldırmak için:

```bash
# 1. Virtual environment'ı silin
rm -rf venv/

# 2. Veritabanını silin
rm -rf atlas_vector_db/

# 3. Proje klasörünü silin
cd ..
rm -rf virabis-design-mcp/

# 4. Ollama modelini silin (opsiyonel)
ollama rm bge-m3
```

---

## 📚 Sonraki Adımlar

Kurulum tamamlandıktan sonra:

1. **[Hızlı Başlangıç](docs/QUICKSTART.md)** - İlk sorgularınızı yapın
2. **[Kullanım Kılavuzu](docs/README.md)** - Tüm özellikleri keşfedin
3. **[Mimari](docs/ARCHITECTURE.md)** - Nasıl çalıştığını öğrenin

---

**Yardıma mı ihtiyacınız var?**
- [GitHub Issues](https://github.com/yourusername/virabis-design-mcp/issues)
- [Dokümantasyon](docs/)
- [Sorun Giderme](docs/README.md#sorun-giderme)
