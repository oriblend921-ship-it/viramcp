#!/usr/bin/env python3
"""
Vector Indexer - Godot Projelerini ChromaDB'ye İndeksler
BGE-M3 embedding modeli ile semantik arama için vektör veritabanı oluşturur.
Orion Aethelred - Stratejik Derinlik Mimarı
"""

import os
import ollama
import chromadb
from pathlib import Path
from typing import List, Dict, Optional
from tqdm import tqdm

# --- STRATEJİK AYARLAR ---
# NOT: Bu path'leri kendi projenize göre düzenleyin!
# Örnek kullanım için varsayılan path'ler
PROJECT_PATHS = [
    Path(__file__).parent.parent / "godot_office" / "projects",  # Godot projeleri
    Path(__file__).parent.parent / "ozy_office",                 # Tasarım dokümanları
    Path(__file__).parent.parent / "core"                        # .NET Core library
]
# Veritabanı yolu - proje klasöründe oluşturulur
DB_PATH = Path(__file__).parent / "atlas_vector_db"
MODEL_NAME = "bge-m3"
COLLECTION_NAME = "virabis_memory"

# İndekslenecek dosya uzantıları
EXTENSIONS = {
    '.gd',      # GDScript
    '.tscn',    # Godot Scene
    '.tres',    # Godot Resource
    '.gdshader',# Godot Shader
    '.txt',     # Text
    '.md',      # Markdown
    '.json',    # JSON
    '.cfg',     # Config
    '.cs'       # C# (Virabis.Core)
}

class AtlasIndexer:
    """Virabis Hafıza Sistemi - Zırhlı İndeksleme Motoru"""
    
    def __init__(self):
        """Meticulous Initialization"""
        # ChromaDB bağlantısı - en stabil yöntem
        self.client = chromadb.PersistentClient(path=str(DB_PATH))
        self.collection = self.client.get_or_create_collection(name=COLLECTION_NAME)
        print(f"[OK] Atlas Veritabanı Hazır: {DB_PATH}")
        print(f"[MODEL] Model: {MODEL_NAME}")
        print(f"[PATHS] Hedef Klasörler:")
        for path in PROJECT_PATHS:
            print(f"   - {path}")
        print("-" * 50)
    
    def get_embedding(self, text: str) -> List[float]:
        """
        Ollama üzerinden BGE-M3 ile en stabil embedding çağrısı.
        Eski/yeni tüm Ollama sürümleriyle uyumlu format.
        """
        try:
            response = ollama.embeddings(model=MODEL_NAME, prompt=text)
            return response["embedding"]
        except Exception as e:
            print(f"[WARNING] Embedding hatası: {e}")
            return None
    
    def read_file_safe(self, file_path: Path) -> Optional[str]:
        """
        Dosyayı güvenli şekilde oku - çoklu encoding desteği.
        Bozuk karakterli dosyalarda bile çökmez.
        """
        encodings = ['utf-8', 'latin-1', 'cp1252', 'iso-8859-1']
        
        for encoding in encodings:
            try:
                with open(file_path, 'r', encoding=encoding) as f:
                    return f.read()
            except (UnicodeDecodeError, UnicodeError):
                continue
            except Exception as e:
                print(f"[WARNING] Okunamadı: {file_path.name} - {e}")
                return None
        
        print(f"[WARNING] Encoding hatası: {file_path.name}")
        return None
    
    def process_files(self):
        """
        Proje klasörlerini tarar ve dosyaları indexler.
        Zırh: file_name değişkeni try bloğundan önce tanımlanır.
        """
        # Dosya listesi oluştur
        files_to_index = []
        for project_path in PROJECT_PATHS:
            if not project_path.exists():
                print(f"[WARNING] Klasör bulunamadı: {project_path}")
                continue
                
            for root, _, files in os.walk(project_path):
                for file in files:
                    if any(file.endswith(ext) for ext in EXTENSIONS):
                        files_to_index.append(Path(root) / file)
        
        if not files_to_index:
            print(f"[WARNING] İndexlenecek dosya bulunamadı!")
            return
        
        print(f"[START] {len(files_to_index)} dosya analiz ediliyor...\n")
        
        success_count = 0
        error_count = 0
        
        for file_path in tqdm(files_to_index, desc="İndexleniyor"):
            # ZIRH: file_name'i try bloğundan ÖNCE tanımla
            file_name = file_path.name
            
            try:
                # Dosyayı oku
                content = self.read_file_safe(file_path)
                if not content or len(content.strip()) < 10:
                    continue
                
                # Embedding oluştur
                embedding = self.get_embedding(content)
                if not embedding:
                    error_count += 1
                    continue
                
                # Metadata hazırla
                line_count = len(content.splitlines())
                file_size = len(content)
                
                # ChromaDB'ye ekle - upsert ile güvenli
                self.collection.upsert(
                    ids=[str(file_path)],
                    documents=[content],
                    metadatas=[{
                        "path": str(file_path),
                        "name": file_name,
                        "lines": line_count,
                        "size": file_size,
                        "type": file_path.suffix
                    }],
                    embeddings=[embedding]
                )
                
                success_count += 1
                
            except Exception as e:
                error_count += 1
                print(f"\n[WARNING] Hata ({file_name}): {str(e)}")
        
        # Sonuç raporu
        print("\n" + "=" * 50)
        print("[COMPLETE] İndexleme Tamamlandı!")
        print(f"[OK] Başarılı: {success_count} dosya")
        if error_count > 0:
            print(f"[WARNING] Hatalı: {error_count} dosya")
        print(f"[DB] Veritabanı: {DB_PATH}")
        print(f"[STATS] Toplam: {self.collection.count()} kayıt")
    
    def search(self, query: str, n_results: int = 5) -> List[Dict]:
        """Semantik arama yap"""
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
                formatted_results.append({
                    "file": results['metadatas'][0][i]['name'],
                    "path": results['metadatas'][0][i]['path'],
                    "lines": results['metadatas'][0][i].get('lines', 0),
                    "content": results['documents'][0][i][:200] + "...",
                    "distance": results['distances'][0][i] if 'distances' in results else None
                })
            
            return formatted_results
        except Exception as e:
            print(f"[WARNING] Arama hatası: {e}")
            return []
    
    def get_stats(self) -> Dict:
        """Veritabanı istatistikleri"""
        return {
            "total_documents": self.collection.count(),
            "collection_name": COLLECTION_NAME,
            "embedding_model": MODEL_NAME,
            "db_path": str(DB_PATH),
            "project_paths": [str(p) for p in PROJECT_PATHS]
        }

def main():
    """
    Ana fonksiyon - Orion Aethelred Stratejik Derinlik Mimarı
    """
    print("=" * 50)
    print("[VIRABIS ATLAS] Hafıza İndeksleme Sistemi")
    print("=" * 50)
    
    # Dizin kontrolü
    missing_paths = [p for p in PROJECT_PATHS if not p.exists()]
    if missing_paths:
        print(f"[WARNING] Bazı klasörler bulunamadı:")
        for path in missing_paths:
            print(f"   - {path}")
    
    # İndeksleyici başlat
    indexer = AtlasIndexer()
    
    # Mevcut durum
    stats_before = indexer.get_stats()
    print(f"[STATS] Mevcut Kayıt: {stats_before['total_documents']}\n")
    
    # İndeksleme işlemi
    indexer.process_files()
    
    # Test araması
    print("\n" + "=" * 50)
    print("[SEARCH] Test Araması: 'combat system'")
    print("-" * 50)
    results = indexer.search("combat system", n_results=3)
    
    if results:
        for i, result in enumerate(results, 1):
            print(f"\n{i}. [FILE] {result['file']} ({result['lines']} satır)")
            print(f"   [PATH] {result['path']}")
            print(f"   [PREVIEW] {result['content']}")
    else:
        print("[WARNING] Sonuç bulunamadı veya henüz içerik yok.")
    
    print("\n" + "=" * 50)
    print("[OK] Virabis'in beyni artık güncel!")
    print("=" * 50)


if __name__ == "__main__":
    # Orion Aethelred - Stratejik Derinlik Mimarı Devreye Giriyor
    main()
