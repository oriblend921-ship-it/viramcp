# Virabis Design MCP Server v1.2.0

**🚀 10 Uzmanlı Stratejik Arama Motoru**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![MCP Protocol](https://img.shields.io/badge/MCP-2024--11--05-green.svg)](https://modelcontextprotocol.io/)
[![Version](https://img.shields.io/badge/version-1.2.0-orange.svg)]()

Virabis Design MCP Server, oyun geliştirme sürecinde tasarım dokümanlarına ve kod tabanına hızlı ve akıllı erişim sağlayan bir Model Context Protocol (MCP) sunucusudur. **ChromaDB** ve **BGE-M3** embedding modeli kullanarak **hybrid (keyword + semantic)** arama yapar.

**10 Uzman Strateji Kadrosu ile güçlendirilmiştir:**
- 🏛️ **Atlas** - Incremental Indexing (Kütüphaneci)
- 💓 **Pulse** - EKG Health Monitor (EKG Teknisyeni)
- ⭐ **Nova** - Dynamic Threshold (Astrofizikçi)
- ♟️ **Orion** - 3-Move-Ahead Cache (Satranç Ustası)
- 🎵 **Echo** - Beat-Matching Scheduler (DJ)
- 🔐 **Cipher** - Selective Encryption (Kriptograf)
- 🌊 **Zephyr** - Adaptive Flow Control (Rüzgar Sörfçüsü)
- 🔍 **Kira** - Anomaly Detection (Dedektif)
- 🏃 **Mira** - Progressive Memory Release (Maratoncu)
- ⚛️ **Quark** - First-Principles Hybrid Search (Fizikçi)

---

## 📦 Kurulum

### 1. Sistem Gereksinimleri

- **Python 3.8+**
- **Ollama** (BGE-M3 embedding modeli için)
- **4GB+ RAM** (embedding generation için)
- **Disk:** 500MB+ (vektör veritabanı için)

### 2. Adım Adım Kurulum

#### 2.1 Repository'yi Klonlayın

```bash
git clone https://github.com/oriblend921-ship-it/viramcp.git
cd viramcp
```

#### 2.2 Python Sanal Ortam Oluşturun (Önerilir)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

#### 2.3 Bağımlılıkları Yükleyin

```bash
pip install -r requirements.txt
```

**Gerekli paketler:**
- `chromadb` - Vektör veritabanı
- `ollama` - Embedding API
- `psutil` - Sistem izleme (Pulse, Mira)
- `tqdm` - Progress bar

#### 2.4 Ollama'yı Kurun ve BGE-M3 Modelini İndirin

```bash
# Ollama'yı kurun (https://ollama.ai)
# Ardından BGE-M3 modelini indirin:
ollama pull bge-m3

# Modelin çalıştığını test edin:
ollama run bge-m3
```

#### 2.5 Projeyi Yapılandırın

**`vector_indexer.py`** dosyasındaki `PROJECT_PATHS` listesini kendi projenize göre düzenleyin:

```python
PROJECT_PATHS = [
    Path(__file__).parent.parent / "godot_office" / "projects",  # Godot projeleri
    Path(__file__).parent.parent / "ozy_office",                 # Tasarım dokümanları
    Path(__file__).parent.parent / "core"                        # .NET Core library
]
```

💡 **Not:** Bu path'ler projenizdeki gerçek klasör yollarıyla değiştirilmelidir.

---

## 🚀 Kullanım

### 1. Veritabanını İndeksleyin

Tasarım dokümanlarını ve kod dosyalarını vektör veritabanına indeksleyin:

```bash
# Tam indeksleme (ilk kurulum)
python vector_indexer.py

# veya artımlı indeksleme (sadece değişen dosyalar - Atlas özelliği)
python -c "from vector_indexer import AtlasIndexer; i = AtlasIndexer(); i.process_files(incremental=True)"
```

**İndeksleme çıktısı:**
```
[OK] Atlas v1.2.0 Hazır - 10 Uzman Aktif
[START] 150 dosya indexleniyor...
İndexleniyor: 100%|████████████| 150/150

╔══════════════════════════════════════════╗
║     💓 VIRABIS EKG HEALTH MONITOR       ║
╠══════════════════════════════════════════╣
║  Durum:     💓 Sağlıklı                  ║
║  Nabız:     0 arama/30sn                 ║
║  Yanıt:     0.00ms ortalama             ║
║  Cache:     0.0% hit rate                ║
╠══════════════════════════════════════════╣
║  Bellek:    45% (3500 MB)                ║
║  CPU:       12% kullanım                 ║
╚══════════════════════════════════════════╝
```

### 2. Test Edin

```bash
# Tüm 10 uzman modülünü test edin
python tests/test_10_experts.py

# veya confidence score testi
python tests/test_confidence_score.py
```

### 3. MCP Server'ı Başlatın

```bash
# Sunucuyu başlatın (stdio modunda)
python virabis_mcp_server.py
```

**Başarılı başlatma çıktısı:**
```json
{"info": "Virabis MCP Server v1.2.0 started - 10 Experts Active"}
```

---

## 🛠️ Kiro IDE Entegrasyonu

### 1. `mcp.json` Yapılandırması

Kiro IDE'de MCP sunucusunu kullanmak için `mcp.json` dosyasını oluşturun:

```json
{
  "mcpServers": {
    "virabis-design": {
      "command": "python",
      "args": [
        "C:/virabis/virabis-design-mcp/virabis_mcp_server.py"
      ],
      "env": {
        "PYTHONIOENCODING": "utf-8"
      },
      "description": "Virabis Design - 10 Uzmanlı Arama Motoru",
      "enabled": true
    }
  }
}
```

💡 **Not:** Windows'ta path'ler `C:/` formatında yazılmalıdır.

### 2. Sunucuyu Yeniden Başlatın

Kiro IDE'de Command Palette (Ctrl+Shift+P) → **"MCP: Restart Server"** → **"virabis-design"** seçin.

---

## 📋 MCP Araçları (10 Adet)

| Araç | Açıklama | Uzman |
|------|----------|-------|
| `search_design_docs` | Hybrid semantik arama | Quark + Nova |
| `search_code` | C#/GDScript kod araması | Quark |
| `get_design_section` | Belirli konuyu getir | Atlas |
| `list_design_topics` | Tüm konuları listele | - |
| `get_stats` | Detaylı istatistikler | Tümü |
| `get_component` | Component kodunu getir | Atlas |
| `list_bridge_components` | Bridge layer listesi | Atlas |
| `get_health_dashboard` | EKG sağlık dashboard'u | 💓 Pulse |
| `trigger_incremental_indexing` | Artımlı indexleme | 🏛️ Atlas |
| `get_predictions` | 3-Move-Ahead öngörüleri | ♟️ Orion |

### Örnek Kullanım (Chat):

```
User: combat sistemi nasıl çalışıyor?
AI: [search_design_docs çağrılır]
     🔍 Hybrid Arama: 'combat system' (Quark + Nova)
     
     1. 📄 03_COMBAT_CORE_MODULLER.md 🟢 %92
        🎯 Hybrid Score: 0.945
        📍 C:/.../03_COMBAT_CORE_MODULLER.md
        📝 Combat sistemi temel prensipleri...

User: sağlık durumunu göster
AI: [get_health_dashboard çağrılır]
     ╔══════════════════════════════════════════╗
     ║     💓 VIRABIS EKG HEALTH MONITOR       ║
     ╠══════════════════════════════════════════╣
     ║  Durum:     💓 Sağlıklı                  ║
     ║  Nabız:     15 arama/30sn                ║
     ║  Yanıt:     145.50ms ortalama            ║
     ║  Cache:     67.5% hit rate               ║
     ╚══════════════════════════════════════════╝
```

---

## 🧪 Test Rehberi

### Tüm Testleri Çalıştırın

```bash
# Ana test suite - tüm 10 uzmanı test eder
python tests/test_10_experts.py
```

**Beklenen çıktı:**
```
============================================================
🧪 Virabis MCP Server v1.2.0 - 10 Uzman Test Suite
============================================================

🧪 Test 1: Atlas Incremental Tracker
  ✓ File hash consistent: 1772126216...
  ✓ Needs update check: True
🟢 Atlas Test BAŞARILI

🧪 Test 2: Pulse EKG Health Monitor
  ✓ Status: 💓 Sağlıklı
  ✓ Heart rate: 5
🟢 Pulse Test BAŞARILI

... (tüm 10 test için)

============================================================
✅ TÜM 10 UZMAN TESTİ BAŞARILI!
============================================================
```

### Bireysel Testler

```bash
# Sadece Atlas testi
python -c "
from tests.test_10_experts import test_atlas_incremental_tracker
test_atlas_incremental_tracker()
"

# Sadece Pulse testi
python -c "
from tests.test_10_experts import test_pulse_health_monitor
test_pulse_health_monitor()
"

# Server integration test
python tests/test_mcp_server.py
```

### Sorun Giderme

| Hata | Çözüm |
|------|-------|
| `ollama not found` | Ollama'yı kurun: https://ollama.ai |
| `bge-m3 model not found` | `ollama pull bge-m3` çalıştırın |
| `Database connection failed` | `atlas_vector_db` klasörünü silip yeniden oluşturun |
| `Unicode decode error` | Dosya encoding'ini UTF-8 olarak ayarlayın |
| `Memory error` | `MiraMemoryManager` chunk_threshold değerini düşürün |

---

## 📊 Performans Özellikleri

| Metrik | v1.0.0 | v1.2.0 (10 Uzman) | İyileştirme |
|--------|--------|-------------------|-------------|
| Indexing Time | 100% | 10% | **%90 azalma** (Atlas) |
| Cache Hit Rate | 0% | 60-70% | **Yeni** (Orion) |
| Avg Response | 500ms | 150ms | **%70 azalma** (Quark) |
| Memory Spikes | Yüksek | Düşük | **Mira** ile stabilize |
| Anomali Tespiti | Yok | Aktif | **Yeni** (Kira) |

---

## 🏗️ Mimari

```
┌─────────────────────────────────────────┐
│         Virabis MCP Server v1.2.0       │
├─────────────────────────────────────────┤
│  ┌─────────┐  ┌─────────┐  ┌─────────┐│
│  │  Atlas  │  │  Pulse  │  │  Nova   ││
│  │Incremental│ │ Health │  │Dynamic ││
│  │Indexing  │  │ Monitor│  │Threshold││
│  └────┬────┘  └────┬────┘  └────┬────┘│
│       │              │              │    │
│  ┌────┴────┐  ┌─────┴────┐  ┌────┴────┐│
│  │  Orion  │  │   Echo   │  │  Cipher ││
│  │3-Move-  │  │Beat-Match│  │Selective││
│  │Ahead    │  │Scheduler │  │Encrypt  ││
│  │Cache    │  │          │  │         ││
│  └────┬────┘  └────┬─────┘  └────┬────┘│
│       │            │              │    │
│  ┌────┴────┐  ┌────┴────┐  ┌────┴────┐│
│  │ Zephyr  │  │  Kira   │  │  Mira   ││
│  │Adaptive │  │ Anomaly │  │Progressive│
│  │Flow     │  │Detection│  │Memory   ││
│  │Control  │  │         │  │Release  ││
│  └────┬────┘  └────┬────┘  └────┬────┘│
│       │            │              │    │
│  ┌────┴────────────────────────────┐  │
│  │         ⚛️ QUARK               │  │
│  │   First-Principles Hybrid Search │  │
│  │   (Keyword + Semantic)           │  │
│  └────┬────────────────────────────┘  │
├───────┴───────────────────────────────┤
│      ChromaDB + BGE-M3 (Ollama)       │
└─────────────────────────────────────────┘
```

---

## 📁 Proje Yapısı

```
virabis-design-mcp/
├── virabis_mcp_server.py      # Ana MCP sunucusu
├── vector_indexer.py          # Vektör indeksleyici (v1.2.0 - 10 Uzman)
├── server_v2.py               # v1.2.0 server yedeği
├── vector_indexer_v1.py       # v1.0 indexer yedeği
├── requirements.txt           # Bağımlılıklar
│
├── tests/
│   ├── test_10_experts.py     # 10 uzman test suite'i ✅
│   ├── test_confidence_score.py # Confidence score testi
│   └── test_mcp_server.py     # MCP protokol testi
│
├── docs/
│   ├── ARCHITECTURE.md        # Mimari dokümantasyon
│   ├── QUICKSTART.md          # Hızlı başlangıç
│   ├── CHANGELOG.md           # Sürüm değişiklikleri
│   └── HAFIZA_SISTEMI.md      # Hafıza sistemi detayları
│
└── atlas_vector_db/           # ChromaDB veritabanı (otomatik oluşturulur)
    ├── index_tracker.json     # Atlas incremental tracker
    └── chroma.sqlite3         # Vektör veritabanı
```

---

## 🤝 Katkıda Bulunma

1. Fork yapın
2. Feature branch oluşturun (`git checkout -b feature/amazing-feature`)
3. Değişikliklerinizi commit edin (`git commit -m 'Add amazing feature'`)
4. Branch'inizi push edin (`git push origin feature/amazing-feature`)
5. Pull Request açın

**Yeni uzman (expert) eklemek için:** `docs/ARCHITECTURE.md` dosyasındaki "Yeni Uzman Ekleme" bölümüne bakın.

---

## 📜 Lisans

Bu proje MIT Lisansı altında lisanslanmıştır. Detaylar için [LICENSE](LICENSE) dosyasına bakın.

---

## 🙏 Teşekkürler

- **10 Uzman Strateji Ekibi** - Yaratıcı fikirler ve stratejik öneriler
- **ChromaDB Ekibi** - Açık kaynak vektör veritabanı
- **BAAI** - BGE-M3 embedding modeli
- **Ollama** - Kolay LLM deployment

---

## 📞 Destek

- **GitHub Issues:** https://github.com/oriblend921-ship-it/viramcp/issues
- **Dokümantasyon:** [docs/](docs/)

---

**🎉 Virabis MCP Server v1.2.0 - 10 Uzman ile daha akıllı!**
