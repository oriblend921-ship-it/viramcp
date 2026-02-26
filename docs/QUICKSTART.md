# Virabis Design MCP Server - Hızlı Başlangıç

Bu rehber, Virabis Design MCP Server'ı 5 dakikada çalıştırmanızı sağlar.

---

## ⚡ 5 Dakikada Kurulum

### 1. Python Bağımlılıklarını Yükleyin (1 dk)

```bash
pip install chromadb ollama tqdm
```

veya

```bash
pip install -r requirements.txt
```

---

### 2. Ollama'yı Kurun (2 dk)

**Windows:**
1. [Ollama'yı indirin](https://ollama.ai/download)
2. Kurulumu çalıştırın
3. BGE-M3 modelini yükleyin:

```bash
ollama pull bge-m3
```

**Kontrol:**
```bash
ollama list
# bge-m3 modelini görmelisiniz
```

---

### 3. Veritabanını İndexleyin (1 dk)

```bash
python vector_indexer.py
```

**Beklenen Çıktı:**
```
[COMPLETE] İndexleme Tamamlandı!
[OK] Başarılı: 204 dosya
[STATS] Toplam: 220 kayıt
```

---

### 4. Server'ı Test Edin (30 sn)

```bash
python virabis_mcp_server.py
```

Server başladığında stdin'den komut bekler. Test için:

```json
{"jsonrpc":"2.0","id":1,"method":"initialize","params":{}}
```

**Beklenen Yanıt:**
```json
{"jsonrpc":"2.0","id":1,"result":{"protocolVersion":"2024-11-05",...}}
```

Ctrl+C ile çıkın.

---

### 5. Kiro IDE'de Kullanın (30 sn)

`.kiro/settings/mcp.json` dosyasını düzenleyin:

```json
{
  "mcpServers": {
    "virabis-design": {
      "command": "python",
      "args": ["C:/virabis/mcp_office/virabis_mcp_server.py"],
      "env": {
        "PYTHONIOENCODING": "utf-8"
      }
    }
  }
}
```

**Not:** `C:/virabis/mcp_office/virabis_mcp_server.py` yolunu kendi projenize göre düzenleyin.

Kiro IDE'yi yeniden başlatın. MCP Server panelinde `virabis-design` server'ının "running" durumda olduğunu görmelisiniz.

---

## 🎯 İlk Sorgunuz

Kiro'ya şunu sorun:

```
"Stealth sistem nasıl çalışır?"
```

Kiro otomatik olarak MCP server'ı kullanarak ilgili dokümanları bulacak ve size özetleyecektir.

---

## 🔍 Test Sorguları

### Tasarım Dokümanları

```
"Combat system nasıl çalışır?"
"Multi-hit mekanizması nedir?"
"Friendly fire nasıl engellenir?"
"Progression sistemi nasıl tasarlanmış?"
```

### Kod Tabanı

```
"DamageSystem'de crit nasıl hesaplanıyor?"
"Entity class'ı nasıl tanımlanmış?"
"CombatEntityNode bridge implementasyonu"
"HealthComponent validation nasıl yapılıyor?"
```

### Mimari

```
"Bridge layer'da hangi component'ler var?"
"Core layer'da hangi modüller var?"
"Mimari ayrım nasıl yapılmış?"
```

---

## 🐛 Sorun mu Yaşıyorsunuz?

### Ollama çalışmıyor

```bash
# Ollama servisini başlatın
ollama serve

# Model kontrolü
ollama list | grep bge-m3
```

### Veritabanı boş

```bash
# Yeniden indexleyin
python vector_indexer.py
```

### Server başlamıyor

```bash
# Python versiyonunu kontrol edin (3.8+ gerekli)
python --version

# Bağımlılıkları yeniden yükleyin
pip install --upgrade chromadb ollama
```

---

## 📚 Daha Fazla Bilgi

- **Detaylı Dokümantasyon:** [README.md](README.md)
- **MCP Protocol:** https://modelcontextprotocol.io/
- **Ollama Docs:** https://ollama.ai/docs

---

## ✅ Başarılı Kurulum Kontrolü

Aşağıdaki komutları çalıştırın:

```bash
# 1. Python bağımlılıkları
python -c "import chromadb, ollama; print('✅ Bağımlılıklar OK')"

# 2. Ollama servisi
ollama list | grep bge-m3 && echo "✅ Ollama OK"

# 3. Veritabanı
python -c "import chromadb; c=chromadb.PersistentClient(path='atlas_vector_db'); print(f'✅ DB OK ({c.get_collection(\"virabis_memory\").count()} doküman)')"
```

Hepsi ✅ ise kurulum başarılı!

---

**Yardıma mı ihtiyacınız var?** README.md dosyasındaki "Sorun Giderme" bölümüne bakın.
