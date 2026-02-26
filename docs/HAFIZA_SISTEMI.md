# Hafıza Sistemi - BGE-M3 ile Lokal Embedding

## 🧠 Sistem Mimarisi

Bu MCP yapılandırması, tamamen lokal çalışan bir hafıza ve embedding sistemi sağlar:

```
┌─────────────────────────────────────────────┐
│           Kiro AI Assistant                 │
└─────────────────┬───────────────────────────┘
                  │
        ┌─────────┴─────────┐
        │   MCP Servers     │
        └─────────┬─────────┘
                  │
    ┌─────────────┼─────────────┐
    │             │             │
┌───▼────┐  ┌────▼─────┐  ┌───▼──────┐
│ Memory │  │Embedding │  │  Files   │
│ Server │  │ Storage  │  │  Server  │
└────────┘  └────┬─────┘  └──────────┘
                 │
            ┌────▼─────┐
            │  Ollama  │
            │  BGE-M3  │
            └──────────┘
```

## 📦 Kurulu Bileşenler

### 1. Atlas Memory (@modelcontextprotocol/server-memory)
Kısa vadeli hafıza yönetimi için kullanılır.

### 2. Embedding Storage (mcp-embedding-storage)
BGE-M3 modeli ile semantik arama ve uzun vadeli hafıza.

**Özellikler:**
- 🌍 100+ dil desteği
- 🔒 Tamamen lokal (veriler dışarı çıkmaz)
- 💰 Ücretsiz (API maliyeti yok)
- ⚡ Hızlı (lokal GPU/CPU kullanımı)
- 🎯 Multi-fonksiyonel retrieval (dense, multi-vector, sparse)

### 3. Godot Files (@modelcontextprotocol/server-everything)
Godot projelerine dosya sistemi erişimi.

## 🎯 BGE-M3 Model Özellikleri

```
Model: bge-m3:latest
Boyut: 1.2 GB
Diller: 100+ (Türkçe dahil)
Embedding Boyutu: 1024
Retrieval Tipleri: Dense, Multi-Vector, Sparse
```

### Neden BGE-M3?

1. **Multi-Functionality**: Üç farklı retrieval yöntemi
2. **Multi-Linguality**: Türkçe dahil 100+ dil
3. **Lokal**: Tüm işlemler bilgisayarında
4. **Ücretsiz**: API maliyeti yok
5. **Hızlı**: Lokal GPU/CPU kullanımı

## 🚀 Kullanım

### Embedding Oluşturma

MCP sunucusu otomatik olarak içerik için embedding oluşturur:

```bash
# Ollama'nın çalıştığından emin ol
ollama list

# BGE-M3 modelinin yüklü olduğunu kontrol et
# bge-m3:latest görmelisin
```

### Semantik Arama

Kiro üzerinden doğal dille arama yapabilirsin:

```
"Godot projesinde karakter hareket sistemi ile ilgili 
 daha önce ne konuşmuştuk?"
```

Sistem otomatik olarak:
1. Soruyu BGE-M3 ile embedding'e çevirir
2. Hafızada semantik arama yapar
3. En alakalı sonuçları getirir

## ⚙️ Yapılandırma

### Ollama Ayarları

`.env` dosyasında:
```env
EMBEDDING_PROVIDER=ollama
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_EMBEDDING_MODEL=bge-m3
```

### MCP Ayarları

`mcp.json` dosyasında embedding-storage sunucusu BGE-M3 kullanacak şekilde yapılandırıldı.

## 🔧 Sorun Giderme

### Ollama Çalışmıyor

```bash
# Ollama'yı başlat
ollama serve
```

### BGE-M3 Yüklü Değil

```bash
# Modeli indir (1.2 GB)
ollama pull bge-m3
```

### MCP Sunucusu Bağlanamıyor

1. Ollama'nın çalıştığından emin ol: `ollama list`
2. Port 11434'ün açık olduğunu kontrol et
3. Kiro'yu yeniden başlat

## 📊 Performans

**Tipik Kullanım:**
- Embedding oluşturma: ~50ms/belge
- Semantik arama: ~100ms
- Hafıza boyutu: Sınırsız (disk alanına bağlı)

**Kaynak Kullanımı:**
- RAM: ~2-4 GB (model yüklü iken)
- GPU: Varsa kullanılır (çok daha hızlı)
- CPU: Modern CPU'larda yeterli hızda

## 🎓 İleri Seviye

### Farklı Embedding Modeli Kullanma

Eğer farklı bir model denemek istersen:

```bash
# Örnek: nomic-embed-text
ollama pull nomic-embed-text
```

`.env` dosyasını güncelle:
```env
OLLAMA_EMBEDDING_MODEL=nomic-embed-text
```

### Çoklu Dil Desteği

BGE-M3 otomatik olarak dili algılar, ekstra yapılandırma gerekmez:
- Türkçe ✅
- İngilizce ✅
- 100+ dil ✅

## 🔐 Gizlilik

Tüm veriler lokal kalır:
- ✅ Embedding'ler bilgisayarında oluşturulur
- ✅ Hafıza lokal saklanır
- ✅ Hiçbir veri dışarı gönderilmez
- ✅ API anahtarı gerekmez
- ✅ İnternet bağlantısı gerekmez (model indirildikten sonra)

---

Mutlu kodlamalar! 🚀
