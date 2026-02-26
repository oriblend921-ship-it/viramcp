# Virabis Design MCP Server

**Semantik Arama ile Tasarım Dokümanlarına Akıllı Erişim**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![MCP Protocol](https://img.shields.io/badge/MCP-2024--11--05-green.svg)](https://modelcontextprotocol.io/)

Virabis Design MCP Server, oyun geliştirme sürecinde tasarım dokümanlarına ve kod tabanına hızlı ve akıllı erişim sağlayan bir Model Context Protocol (MCP) sunucusudur. ChromaDB ve BGE-M3 embedding modeli kullanarak semantik arama yapar.

---

## 🚀 Hızlı Başlangıç

```bash
# 1. Bağımlılıkları yükle
pip install -r requirements.txt

# 2. Ollama ve BGE-M3 modelini kur
ollama pull bge-m3

# 3. Konfigürasyonu düzenle
# virabis_mcp_server.py ve vector_indexer.py dosyalarında
# DB_PATH ve PROJECT_PATHS değişkenlerini kendi projenize göre ayarlayın

# 4. Veritabanını indexle
python vector_indexer.py

# 5. Server'ı başlat
python virabis_mcp_server.py
```

**Detaylı kurulum:** [docs/QUICKSTART.md](docs/QUICKSTART.md)

---

## ✨ Özellikler

- 🔍 **Semantik Arama** - Doğal dil sorguları ile anlam bazlı arama
- 📚 **Tasarım Dokümanları** - 12 kategoriye ayrılmış tasarım dokümanları
- 💻 **Kod Tabanı Araması** - C# ve GDScript dosyalarında arama
- ⚡ **Yüksek Performans** - %60-70 token tasarrufu, 1-3 saniye yanıt
- 🌍 **Çoklu Dil** - Türkçe ve İngilizce destek
- 🔒 **Lokal** - Tüm veriler lokal, internet gerekmez

---

## 📋 Gereksinimler

- **Python 3.8+**
- **Ollama** (BGE-M3 modeli)
- **ChromaDB**
- **Kiro IDE** (veya herhangi bir MCP client)

---

## 🛠️ MCP Tools

Server 7 adet MCP tool sağlar:

| Tool | Açıklama |
|------|----------|
| `search_design_docs` | Tasarım dokümanlarında semantik arama |
| `get_design_section` | Belirli bir tasarım konusunu getir |
| `list_design_topics` | Tüm tasarım konularını listele |
| `search_code` | C# ve GDScript kod arama |
| `get_component` | Belirli bir component'in kodunu getir |
| `list_bridge_components` | Bridge layer component'lerini listele |
| `get_stats` | Veritabanı istatistikleri |

**Detaylı kullanım:** [docs/README.md](docs/README.md)

---

## 📁 Proje Yapısı

```
virabis-design-mcp/
├── virabis_mcp_server.py      # Ana MCP server
├── vector_indexer.py           # Veritabanı indexleme
├── requirements.txt            # Python bağımlılıkları
├── LICENSE                     # MIT lisansı
├── .gitignore                  # Git ignore kuralları
├── README.md                   # Bu dosya
├── CONTRIBUTING.md             # Katkı rehberi
├── CHANGELOG.md                # Versiyon geçmişi
│
├── docs/                       # 📚 Dokümantasyon
│   ├── README.md              # Detaylı kullanım kılavuzu
│   ├── QUICKSTART.md          # Hızlı başlangıç rehberi
│   ├── ARCHITECTURE.md        # Mimari dokümantasyon
│   ├── CHROMADB_REHBER.md     # ChromaDB kullanım rehberi
│   ├── HAFIZA_SISTEMI.md      # Hafıza sistemi dokümantasyonu
│   └── MCP_TOOLS_UPDATE.md    # MCP tools güncelleme notları
│
├── tests/                      # 🧪 Test dosyaları
│   ├── test_mcp_protocol.py   # MCP protocol testleri
│   ├── test_mcp_server.py     # Server testleri
│   ├── test_new_tools.py      # Yeni tool testleri
│   └── quick_test.py          # Hızlı test scripti
│
├── examples/                   # 📝 Örnek dosyalar
│   └── mcp.json.example       # Örnek MCP konfigürasyonu
│
└── atlas_vector_db/            # 💾 ChromaDB veritabanı (gitignore)
    └── chroma.sqlite3          # (indexleme sonrası oluşur)
```

---

## 🔗 Kiro IDE Entegrasyonu

`.kiro/settings/mcp.json` dosyasına ekleyin:

```json
{
  "mcpServers": {
    "virabis-design": {
      "command": "python",
      "args": ["/path/to/virabis-design-mcp/virabis_mcp_server.py"],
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

**Not:** `/path/to/virabis-design-mcp/` yolunu kendi kurulum yolunuza göre düzenleyin.

---

## 💡 Kullanım Örnekleri

### Tasarım Araştırması

```
Kullanıcı: "Stealth sistem nasıl çalışır?"

Kiro (arka planda):
→ search_design_docs("stealth sistem")
→ İlgili dokümanları bulur
→ Kullanıcıya özetler
```

### Kod İnceleme

```
Kullanıcı: "DamageSystem'de crit nasıl hesaplanıyor?"

Kiro (arka planda):
→ search_code("DamageSystem crit", language="cs")
→ DamageSystem.cs dosyasını bulur
→ Crit hesaplama kodunu analiz eder
```

---

## 📊 Performans

| Metrik | Değer |
|--------|-------|
| Token Tasarrufu | %60-70 |
| Yanıt Süresi | 1-3 saniye |
| Doküman Sayısı | 220+ |
| Embedding Model | BGE-M3 (1.2 GB) |
| Vektör Boyutu | 1024-dim |

---

## 🐛 Sorun Giderme

### Server başlamıyor

```bash
# Veritabanını yeniden indexleyin
python vector_indexer.py
```

### Ollama bağlantı hatası

```bash
# Ollama servisini başlatın
ollama serve

# Model kontrolü
ollama list | grep bge-m3
```

**Daha fazla:** [docs/README.md#sorun-giderme](docs/README.md#sorun-giderme)

---

## 📚 Dokümantasyon

- **[Hızlı Başlangıç](docs/QUICKSTART.md)** - 5 dakikada kurulum
- **[Detaylı Kullanım](docs/README.md)** - Tüm özellikler ve kullanım
- **[Mimari](docs/ARCHITECTURE.md)** - Teknik mimari ve tasarım kararları
- **[ChromaDB Rehberi](docs/CHROMADB_REHBER.md)** - Veritabanı kullanımı
- **[Hafıza Sistemi](docs/HAFIZA_SISTEMI.md)** - Hafıza sistemi dokümantasyonu

---

## 🤝 Katkıda Bulunma

1. Fork yapın
2. Feature branch oluşturun (`git checkout -b feature/amazing-feature`)
3. Commit yapın (`git commit -m 'Add amazing feature'`)
4. Push yapın (`git push origin feature/amazing-feature`)
5. Pull Request açın

---

## 📝 Lisans

Bu proje MIT lisansı altında lisanslanmıştır. Detaylar için [LICENSE](LICENSE) dosyasına bakın.

---

## 👤 Yazar

**Orion Aethelred** - Stratejik Derinlik Mimarı

---

## 🙏 Teşekkürler

- **Anthropic** - MCP Protocol
- **ChromaDB Team** - Vector database
- **Ollama Team** - Local AI runtime
- **BAAI** - BGE-M3 embedding model
- **Kiro IDE** - MCP client implementation

---

## 📞 İletişim

- **Proje:** Virabis (Cyberpunk Roguelite Action Game)
- **GitHub:** [virabis-design-mcp](https://github.com/yourusername/virabis-design-mcp)
- **Dokümantasyon:** [docs/](docs/)

---

**Son Güncelleme:** 26 Şubat 2026  
**Versiyon:** 1.0.0  
**Durum:** ✅ Production Ready
