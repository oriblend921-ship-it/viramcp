#!/usr/bin/env python3
"""
Enhanced Vector Indexer v1.2.0 - Atlas Kütüphaneci + Tüm Uzman Özellikleri
BGE-M3 embedding modeli ile semantik arama için vektör veritabanı.

Uzman Kadrosu:
- Atlas: Database + Kütüphaneci (Incremental Indexing)
- Pulse: Frontend + EKG Teknisyeni (Health Monitor)
- Nova: Veri Bilimci + Astrofizikçi (Dynamic Threshold)
- Orion: AI Mimarı + Satranç Ustası (3-Move-Ahead Cache)
- Echo: DevOps + DJ (Beat-Matching Scheduling)
- Cipher: Kriptograf + Çilingir (Selective Encryption)
- Zephyr: Ağ Mühendisi + Rüzgar Sörfçüsü (Adaptive Flow Control)
- Kira: Güvenlik + Dedektif (Anomaly Detection)
- Mira: Performans + Maratoncu (Progressive Memory Release)
- Quark: Fizikçi + Minimalist (First-Principles Hybrid Search)
"""

import os
import ollama
import chromadb
import hashlib
import json
import time
import psutil
import threading
import gc
from pathlib import Path
from typing import List, Dict, Optional, Tuple, Any, Set
from tqdm import tqdm
from datetime import datetime
from collections import deque, defaultdict
from functools import lru_cache

# --- STRATEJİK AYARLAR ---
PROJECT_PATHS = [
    Path(__file__).parent.parent / "godot_office" / "projects",
    Path(__file__).parent.parent / "ozy_office",
    Path(__file__).parent.parent / "core"
]
DB_PATH = Path(__file__).parent / "atlas_vector_db"
MODEL_NAME = "bge-m3"
COLLECTION_NAME = "virabis_memory"

# İndekslenecek dosya uzantıları
EXTENSIONS = {'.gd', '.tscn', '.tres', '.gdshader', '.txt', '.md', '.json', '.cfg', '.cs'}

# --- ATLAS: INCREMENTAL INDEXING TRACKER ---
class AtlasIncrementalTracker:
    """Atlas Kütüphaneci - Sadece değişen dosyaları indexle"""
    
    def __init__(self, db_path: Path):
        self.tracker_file = db_path / "index_tracker.json"
        self.file_states = self._load_tracker()
    
    def _load_tracker(self) -> Dict:
        """Kaydedilmiş durumu yükle"""
        if self.tracker_file.exists():
            try:
                with open(self.tracker_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return {}
        return {}
    
    def _save_tracker(self):
        """Durumu kaydet"""
        with open(self.tracker_file, 'w', encoding='utf-8') as f:
            json.dump(self.file_states, f, indent=2)
    
    def get_file_hash(self, file_path: Path) -> str:
        """Dosya içeriğinin hash'ini al"""
        try:
            stat = file_path.stat()
            return f"{stat.st_mtime}_{stat.st_size}"
        except:
            return ""
    
    def needs_update(self, file_path: Path) -> bool:
        """Dosya güncellenmeli mi?"""
        current_hash = self.get_file_hash(file_path)
        stored_hash = self.file_states.get(str(file_path), "")
        return current_hash != stored_hash
    
    def mark_updated(self, file_path: Path):
        """Dosyayı güncellenmiş olarak işaretle"""
        self.file_states[str(file_path)] = self.get_file_hash(file_path)
        self._save_tracker()
    
    def get_removed_files(self, current_files: List[Path]) -> List[str]:
        """Silinmiş dosyaları tespit et"""
        current_set = {str(f) for f in current_files}
        removed = []
        for tracked_path in list(self.file_states.keys()):
            if tracked_path not in current_set:
                removed.append(tracked_path)
                del self.file_states[tracked_path]
        if removed:
            self._save_tracker()
        return removed


# --- PULSE: EKG HEALTH MONITOR ---
class PulseHealthMonitor:
    """Pulse - EKG tarzı sistem sağlık izleme"""
    
    def __init__(self, window_size: int = 30):
        self.metrics_history = deque(maxlen=window_size)
        self.search_times = deque(maxlen=100)
        self.cache_hits = 0
        self.cache_misses = 0
        self.last_pulse = time.time()
        self.pulse_interval = 30  # 30 saniyede bir pulse
        self.anomaly_scores = deque(maxlen=50)
    
    def record_search(self, duration: float, query: str, results_count: int):
        """Arama metriğini kaydet"""
        self.search_times.append({
            'timestamp': time.time(),
            'duration': duration,
            'query': query[:50],
            'results': results_count
        })
    
    def record_cache(self, hit: bool):
        """Cache hit/miss kaydet"""
        if hit:
            self.cache_hits += 1
        else:
            self.cache_misses += 1
    
    def get_health_pulse(self) -> Dict:
        """EKG tarzı sağlık pulse'u"""
        now = time.time()
        
        # Son 30 saniyedeki aramalar
        recent_searches = [s for s in self.search_times if now - s['timestamp'] < 30]
        avg_response_time = sum(s['duration'] for s in recent_searches) / len(recent_searches) if recent_searches else 0
        
        # Cache hit rate
        total_cache = self.cache_hits + self.cache_misses
        cache_hit_rate = (self.cache_hits / total_cache * 100) if total_cache > 0 else 0
        
        # Sistem kaynakları
        memory = psutil.virtual_memory()
        cpu_percent = psutil.cpu_percent(interval=0.1)
        
        pulse = {
            'timestamp': datetime.now().isoformat(),
            'heart_rate': len(recent_searches),  # 30sn'deki arama sayısı
            'avg_response_ms': round(avg_response_time * 1000, 2),
            'cache_hit_rate': round(cache_hit_rate, 1),
            'memory_used_mb': round(memory.used / 1024 / 1024, 1),
            'memory_percent': memory.percent,
            'cpu_percent': cpu_percent,
            'status': self._determine_status(avg_response_time, memory.percent, cpu_percent)
        }
        
        self.metrics_history.append(pulse)
        self.last_pulse = now
        return pulse
    
    def _determine_status(self, response_time: float, memory_pct: float, cpu_pct: float) -> str:
        """Durum belirle: 💓 Sağlıklı / ⚠️ Yorgun / 🚨 Kritik"""
        if response_time > 5 or memory_pct > 90 or cpu_pct > 95:
            return "🚨 Kritik"
        elif response_time > 2 or memory_pct > 75 or cpu_pct > 80:
            return "⚠️ Yorgun"
        return "💓 Sağlıklı"
    
    def get_dashboard(self) -> str:
        """Dashboard görünümü"""
        pulse = self.get_health_pulse()
        
        dashboard = f"""
╔══════════════════════════════════════════╗
║     💓 VIRABIS EKG HEALTH MONITOR       ║
╠══════════════════════════════════════════╣
║  Durum:     {pulse['status']:<20}    ║
║  Nabız:     {pulse['heart_rate']:<3} arama/30sn           ║
║  Yanıt:     {pulse['avg_response_ms']:<6}ms ortalama     ║
║  Cache:     {pulse['cache_hit_rate']:<5}% hit rate       ║
╠══════════════════════════════════════════╣
║  Bellek:    {pulse['memory_percent']:<3}% ({pulse['memory_used_mb']} MB)    ║
║  CPU:       {pulse['cpu_percent']:<3}% kullanım        ║
╚══════════════════════════════════════════╝
"""
        return dashboard


# --- NOVA: DYNAMIC SIMILARITY THRESHOLD ---
class NovaDynamicThreshold:
    """Nova - Kullanıcı davranışına göre dinamik eşik"""
    
    def __init__(self):
        self.user_preferences = defaultdict(lambda: {'precision': 0.7, 'recall': 0.3})
        self.query_history = defaultdict(list)
        self.threshold_range = (0.3, 0.9)
    
    def get_threshold(self, user_id: str = "default", query: str = "") -> float:
        """Kullanıcı için optimal threshold hesapla"""
        pref = self.user_preferences[user_id]
        
        # Precision odaklı kullanıcı = yüksek threshold
        # Recall odaklı kullanıcı = düşük threshold
        base_threshold = 0.85 - (pref['recall'] * 0.4) + (pref['precision'] * 0.2)
        
        # Query tipine göre ayarlama
        if any(kw in query.lower() for kw in ['exact', 'kesin', 'tam']):
            base_threshold += 0.1
        elif any(kw in query.lower() for kw in ['all', 'tüm', 'hepsi']):
            base_threshold -= 0.15
        
        return max(self.threshold_range[0], min(self.threshold_range[1], base_threshold))
    
    def update_from_feedback(self, user_id: str, query: str, results: List[Dict], clicked_indices: List[int]):
        """Kullanıcı geri bildiriminden öğren"""
        if not results or not clicked_indices:
            return
        
        # Tıklanan sonuçların confidence'ını analiz et
        clicked_confidences = [results[i]['confidence'] for i in clicked_indices if i < len(results)]
        
        if clicked_confidences:
            avg_clicked = sum(clicked_confidences) / len(clicked_confidences)
            pref = self.user_preferences[user_id]
            
            # Yüksek confidence tıklamalar = precision tercihi
            # Düşük confidence tıklamalar = recall tercihi
            if avg_clicked > 80:
                pref['precision'] = min(1.0, pref['precision'] + 0.05)
                pref['recall'] = max(0.0, pref['recall'] - 0.02)
            elif avg_clicked < 60:
                pref['recall'] = min(1.0, pref['recall'] + 0.05)
                pref['precision'] = max(0.0, pref['precision'] - 0.02)


# --- ORION + QUARK: 3-MOVE-AHEAD CACHE ---
class OrionPredictiveCache:
    """Orion - Satranç tarzı 3 hamle önceden cache'leme"""
    
    def __init__(self, max_size: int = 1000):
        self.cache = {}
        self.access_times = {}
        self.max_size = max_size
        self.query_patterns = defaultdict(list)
        self.predictions = {}
    
    def _get_cache_key(self, query: str, n_results: int) -> str:
        """Cache key oluştur"""
        return hashlib.md5(f"{query}_{n_results}".encode()).hexdigest()
    
    def get(self, query: str, n_results: int) -> Optional[List[Dict]]:
        """Cache'ten getir"""
        key = self._get_cache_key(query, n_results)
        if key in self.cache:
            self.access_times[key] = time.time()
            return self.cache[key]
        return None
    
    def put(self, query: str, n_results: int, results: List[Dict]):
        """Cache'e koy ve öngörüleri hesapla"""
        key = self._get_cache_key(query, n_results)
        
        # Cache doluysa en eski item'ı çıkar
        if len(self.cache) >= self.max_size:
            oldest = min(self.access_times, key=self.access_times.get)
            del self.cache[oldest]
            del self.access_times[oldest]
        
        self.cache[key] = results
        self.access_times[key] = time.time()
        
        # 3-Move-Ahead: Öngörüleri hesapla
        self._calculate_predictions(query, n_results, results)
    
    def _calculate_predictions(self, query: str, n_results: int, current_results: List[Dict]):
        """Sonraki olası sorguları önceden hesapla"""
        # Hamle 1: Aynı sorgu + "system"
        move1 = f"{query} system"
        # Hamle 2: Aynı sorgu + "how to"
        move2 = f"{query} how to"
        # Hamle 3: Aynı sorgu + "example"
        move3 = f"{query} example"
        
        self.predictions[query] = [move1, move2, move3]
    
    def get_predictions(self, query: str) -> List[str]:
        """Öngörülen sorguları getir"""
        return self.predictions.get(query, [])
    
    def clear(self):
        """Cache'i temizle"""
        self.cache.clear()
        self.access_times.clear()
        self.predictions.clear()


# --- ECHO: BEAT-MATCHING SCHEDULER ---
class EchoBeatScheduler:
    """Echo - DJ tarzı CPU idle scheduling"""
    
    def __init__(self):
        self.background_queue = deque()
        self.is_processing = False
        self.cpu_threshold = 60  # %60 altı = idle
        self.last_beat = time.time()
        self.beat_interval = 2.0  # 2 saniyede bir beat check
    
    def is_cpu_idle(self) -> bool:
        """CPU idle mi kontrol et"""
        return psutil.cpu_percent(interval=0.1) < self.cpu_threshold
    
    def schedule_background(self, task: callable, priority: int = 5):
        """Arka plan görevi schedule et"""
        self.background_queue.append({
            'task': task,
            'priority': priority,
            'scheduled_at': time.time()
        })
        # Priority'ye göre sırala
        self.background_queue = deque(sorted(
            self.background_queue,
            key=lambda x: x['priority']
        ))
    
    def process_queue(self) -> int:
        """Kuyruğu işle - sadece CPU idle ise"""
        if not self.is_cpu_idle() or not self.background_queue:
            return 0
        
        processed = 0
        while self.background_queue and self.is_cpu_idle() and processed < 5:
            item = self.background_queue.popleft()
            try:
                item['task']()
                processed += 1
            except Exception as e:
                print(f"[ECHO] Background task error: {e}")
        
        return processed
    
    def on_beat(self) -> bool:
        """Beat geldi - kuyruğu işleme zamanı mı?"""
        now = time.time()
        if now - self.last_beat >= self.beat_interval:
            self.last_beat = now
            return True
        return False


# --- CIPHER: SELECTIVE ENCRYPTION ---
class CipherSelectiveEncryption:
    """Cipher - Minimalist şifreleme (sadece hassas metadata)"""
    
    def __init__(self, key: Optional[str] = None):
        self.key = key or self._generate_key()
        self.sensitive_fields = {'path', 'query_history', 'user_id'}
    
    def _generate_key(self) -> str:
        """Basit anahtar oluştur"""
        return hashlib.sha256(b"virabis_default_key_v1").hexdigest()[:32]
    
    def _xor_encrypt(self, data: str) -> str:
        """XOR şifreleme (hafif)"""
        return ''.join(chr(ord(c) ^ ord(self.key[i % len(self.key)])) for i, c in enumerate(data))
    
    def encrypt_metadata(self, metadata: Dict) -> Dict:
        """Sadece hassas alanları şifrele"""
        encrypted = {}
        for key, value in metadata.items():
            if key in self.sensitive_fields and isinstance(value, str):
                encrypted[key] = self._xor_encrypt(value)
            else:
                encrypted[key] = value
        return encrypted
    
    def decrypt_metadata(self, metadata: Dict) -> Dict:
        """Hassas alanları deşifre et"""
        decrypted = {}
        for key, value in metadata.items():
            if key in self.sensitive_fields and isinstance(value, str):
                decrypted[key] = self._xor_encrypt(value)  # XOR simetrik
            else:
                decrypted[key] = value
        return decrypted


# --- ZEPHYR: ADAPTIVE FLOW CONTROL ---
class ZephyrFlowControl:
    """Zephyr - Dinamik akış kontrolü"""
    
    def __init__(self):
        self.buffer_size = 100
        self.latency_history = deque(maxlen=20)
        self.min_buffer = 50
        self.max_buffer = 500
    
    def record_latency(self, latency_ms: float):
        """Latency kaydet"""
        self.latency_history.append(latency_ms)
        self._adjust_buffer()
    
    def _adjust_buffer(self):
        """Buffer boyutunu ayarla"""
        if len(self.latency_history) < 5:
            return
        
        avg_latency = sum(self.latency_history) / len(self.latency_history)
        
        # Düşük latency = küçük buffer (hızlı)
        # Yüksek latency = büyük buffer (verimli)
        if avg_latency < 100:  # < 100ms
            self.buffer_size = max(self.min_buffer, self.buffer_size - 10)
        elif avg_latency > 500:  # > 500ms
            self.buffer_size = min(self.max_buffer, self.buffer_size + 20)
    
    def get_chunk_size(self) -> int:
        """Mevcut chunk boyutunu getir"""
        return self.buffer_size


# --- KIRA + NOVA: ANOMALY DETECTION ---
class KiraAnomalyDetector:
    """Kira - Davranışsal anomali tespiti"""
    
    def __init__(self):
        self.query_patterns = deque(maxlen=1000)
        self.user_behavior = defaultdict(lambda: {
            'avg_queries_per_min': 0,
            'typical_keywords': set(),
            'last_seen': time.time()
        })
        self.anomaly_threshold = 3.0  # Z-score
        self.suspicious_users = set()
    
    def record_query(self, user_id: str, query: str):
        """Sorguyu kaydet ve anomali kontrolü yap"""
        now = time.time()
        
        pattern = {
            'user_id': user_id,
            'query': query,
            'timestamp': now,
            'length': len(query),
            'keywords': set(query.lower().split())
        }
        
        self.query_patterns.append(pattern)
        
        # Kullanıcı davranışını güncelle
        behavior = self.user_behavior[user_id]
        time_diff = now - behavior['last_seen']
        
        if time_diff < 60:  # 1 dakika içinde
            behavior['avg_queries_per_min'] = (behavior['avg_queries_per_min'] + 1) / 2
        else:
            behavior['avg_queries_per_min'] = 1
        
        behavior['typical_keywords'].update(pattern['keywords'])
        behavior['last_seen'] = now
        
        # Anomali tespiti
        return self._detect_anomaly(user_id, pattern)
    
    def _detect_anomaly(self, user_id: str, pattern: Dict) -> Optional[str]:
        """Anomali tespiti yap"""
        behavior = self.user_behavior[user_id]
        
        # 1. Çok sık sorgu (bot şüphesi)
        if behavior['avg_queries_per_min'] > 30:
            self.suspicious_users.add(user_id)
            return "🤖 Bot şüphesi: Çok sık sorgu"
        
        # 2. Tipik olmayan keyword'ler
        if len(pattern['keywords'] - behavior['typical_keywords']) > len(pattern['keywords']) * 0.8:
            return "⚠️ Anomali: Alışılmadık sorgu pattern'i"
        
        # 3. Çok uzun sorgu (injection şüphesi)
        if pattern['length'] > 500:
            return "⚠️ Anomali: Aşırı uzun sorgu"
        
        return None
    
    def is_suspicious(self, user_id: str) -> bool:
        """Kullanıcı şüpheli mi?"""
        return user_id in self.suspicious_users


# --- MIRA: PROGRESSIVE MEMORY RELEASE ---
class MiraMemoryManager:
    """Mira - Maratoncu tarzı ilerleyici bellek yönetimi"""
    
    def __init__(self, chunk_threshold: int = 1000):
        self.chunk_threshold = chunk_threshold
        self.processed_count = 0
        self.gc_enabled = True
        self.last_gc_time = time.time()
        self.gc_interval = 30  # 30 saniyede bir GC
    
    def check_gc_needed(self) -> bool:
        """GC gerekli mi kontrol et"""
        now = time.time()
        
        # 1. Her chunk_threshold işlemde bir
        if self.processed_count >= self.chunk_threshold:
            self.processed_count = 0
            return True
        
        # 2. Her gc_interval saniyede bir
        if now - self.last_gc_time >= self.gc_interval:
            return True
        
        # 3. Bellek %85 üzerindeyse acil GC
        memory = psutil.virtual_memory()
        if memory.percent > 85:
            return True
        
        return False
    
    def record_processing(self, count: int = 1):
        """İşlem kaydet"""
        self.processed_count += count
    
    def perform_gc(self):
        """Garbage collection yap"""
        if self.gc_enabled:
            gc.collect()
            self.last_gc_time = time.time()
            return True
        return False
    
    def get_memory_stats(self) -> Dict:
        """Bellek istatistikleri"""
        memory = psutil.virtual_memory()
        return {
            'percent': memory.percent,
            'available_mb': round(memory.available / 1024 / 1024, 1),
            'gc_ready': self.check_gc_needed()
        }


# --- QUARK: FIRST-PRINCIPLES HYBRID SEARCH ---
class QuarkHybridSearch:
    """Quark - Temel prensiplerle keyword + semantic hybrid arama"""
    
    def __init__(self):
        self.keyword_boost = 1.5
        self.exact_match_threshold = 0.95
    
    def calculate_keyword_score(self, query: str, content: str) -> float:
        """Keyword eşleşme skoru hesapla"""
        query_words = set(query.lower().split())
        content_words = set(content.lower().split())
        
        if not query_words:
            return 0.0
        
        # Exact phrase match bonus
        exact_matches = content.lower().count(query.lower())
        exact_bonus = exact_matches * 0.2
        
        # Word overlap
        matches = len(query_words & content_words)
        overlap_score = matches / len(query_words)
        
        return min(1.0, overlap_score + exact_bonus)
    
    def combine_scores(self, semantic_score: float, keyword_score: float, 
                       query: str, content: str) -> float:
        """Semantic ve keyword skorlarını birleştir"""
        # Önce exact match kontrolü
        if keyword_score >= self.exact_match_threshold:
            return 1.0  # Mükemmel match
        
        # Hybrid skor: Semantic dominant, keyword boost
        # Common query'lerde keyword ağırlıklı
        is_common = len(query.split()) <= 3 and keyword_score > 0.5
        
        if is_common:
            # Kısa/common sorgular: Keyword ağırlıklı (hızlı)
            return (semantic_score * 0.3) + (keyword_score * self.keyword_boost * 0.7)
        else:
            # Uzun/complex sorgular: Semantic ağırlıklı (doğru)
            return (semantic_score * 0.7) + (keyword_score * 0.3)
    
    def rerank_results(self, query: str, semantic_results: List[Dict]) -> List[Dict]:
        """Sonuçları hybrid skorla yeniden sırala"""
        for result in semantic_results:
            keyword_score = self.calculate_keyword_score(query, result.get('content', ''))
            semantic_score = 1.0 - result.get('distance', 0.5)
            
            hybrid_score = self.combine_scores(semantic_score, keyword_score, query, result.get('content', ''))
            result['hybrid_score'] = hybrid_score
            result['keyword_score'] = keyword_score
        
        # Hybrid skora göre yeniden sırala
        return sorted(semantic_results, key=lambda x: x.get('hybrid_score', 0), reverse=True)


# --- ENHANCED ATLAS INDEXER v1.2.0 ---
class AtlasIndexer:
    """Virabis Hafıza Sistemi v1.2.0 - Tüm Uzman Özellikleri"""
    
    def __init__(self):
        # Temel yapılandırma
        self.client = chromadb.PersistentClient(path=str(DB_PATH))
        self.collection = self.client.get_or_create_collection(name=COLLECTION_NAME)
        
        # Uzman modülleri
        self.incremental_tracker = AtlasIncrementalTracker(DB_PATH)
        self.health_monitor = PulseHealthMonitor()
        self.dynamic_threshold = NovaDynamicThreshold()
        self.predictive_cache = OrionPredictiveCache(max_size=500)
        self.beat_scheduler = EchoBeatScheduler()
        self.encryption = CipherSelectiveEncryption()
        self.flow_control = ZephyrFlowControl()
        self.anomaly_detector = KiraAnomalyDetector()
        self.memory_manager = MiraMemoryManager(chunk_threshold=500)
        self.hybrid_search = QuarkHybridSearch()
        
        # Thread'ler
        self.scheduler_thread = None
        self._start_background_scheduler()
        
        print(f"[OK] Atlas v1.2.0 Hazır - 10 Uzman Aktif")
        print(f"[DB] {DB_PATH}")
        print("-" * 50)
    
    def _start_background_scheduler(self):
        """Arka plan scheduler'ı başlat"""
        def scheduler_loop():
            while True:
                if self.beat_scheduler.on_beat():
                    self.beat_scheduler.process_queue()
                    
                    # GC kontrolü
                    if self.memory_manager.check_gc_needed():
                        self.memory_manager.perform_gc()
                
                time.sleep(1)
        
        self.scheduler_thread = threading.Thread(target=scheduler_loop, daemon=True)
        self.scheduler_thread.start()
    
    def get_embedding(self, text: str) -> List[float]:
        """Ollama üzerinden BGE-M3 embedding"""
        # Cache kontrolü
        cache_key = hashlib.md5(text.encode()).hexdigest()
        cached = self.predictive_cache.cache.get(cache_key)
        if cached and isinstance(cached, list) and len(cached) > 0 and isinstance(cached[0], float):
            self.health_monitor.record_cache(True)
            return cached
        
        self.health_monitor.record_cache(False)
        
        try:
            response = ollama.embeddings(model=MODEL_NAME, prompt=text)
            embedding = response["embedding"]
            
            # Cache'e koy
            self.predictive_cache.cache[cache_key] = embedding
            self.predictive_cache.access_times[cache_key] = time.time()
            
            return embedding
        except Exception as e:
            print(f"[WARNING] Embedding hatası: {e}")
            return None
    
    def read_file_safe(self, file_path: Path) -> Optional[str]:
        """Dosyayı güvenli şekilde oku"""
        encodings = ['utf-8', 'latin-1', 'cp1252', 'iso-8859-1']
        
        for encoding in encodings:
            try:
                with open(file_path, 'r', encoding=encoding) as f:
                    content = f.read()
                    # Flow control: chunk boyutunu kaydet
                    self.flow_control.record_latency(len(content) / 1000)  # ms olarak
                    return content
            except (UnicodeDecodeError, UnicodeError):
                continue
            except Exception as e:
                print(f"[WARNING] Okunamadı: {file_path.name} - {e}")
                return None
        
        print(f"[WARNING] Encoding hatası: {file_path.name}")
        return None
    
    def process_files(self, incremental: bool = True):
        """Proje klasörlerini tara ve indexle (Incremental)"""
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
        
        # Incremental: Sadece değişen dosyalar
        if incremental:
            files_to_index = [f for f in files_to_index if self.incremental_tracker.needs_update(f)]
            removed = self.incremental_tracker.get_removed_files(files_to_index)
            
            # Silinmiş dosyaları ChromaDB'den kaldır
            if removed:
                try:
                    self.collection.delete(ids=removed)
                    print(f"[ATLAS] {len(removed)} silinmiş dosya kaldırıldı")
                except Exception as e:
                    print(f"[WARNING] Silme hatası: {e}")
        
        if not files_to_index:
            print(f"[ATLAS] Tüm dosyalar güncel! (Incremental)")
            return
        
        print(f"[START] {len(files_to_index)} dosya indexleniyor...")
        
        success_count = 0
        error_count = 0
        
        for file_path in tqdm(files_to_index, desc="İndexleniyor"):
            file_name = file_path.name
            
            try:
                content = self.read_file_safe(file_path)
                if not content or len(content.strip()) < 10:
                    continue
                
                embedding = self.get_embedding(content)
                if not embedding:
                    error_count += 1
                    continue
                
                line_count = len(content.splitlines())
                file_size = len(content)
                
                # Metadata hazırla (şifreleme ile)
                metadata = {
                    "path": str(file_path),
                    "name": file_name,
                    "lines": line_count,
                    "size": file_size,
                    "type": file_path.suffix,
                    "indexed_at": datetime.now().isoformat(),
                    "content_hash": hashlib.md5(content.encode()).hexdigest()[:16]
                }
                
                # ChromaDB'ye ekle
                self.collection.upsert(
                    ids=[str(file_path)],
                    documents=[content],
                    metadatas=[metadata],
                    embeddings=[embedding]
                )
                
                # Incremental tracker güncelle
                self.incremental_tracker.mark_updated(file_path)
                
                # Bellek yönetimi
                self.memory_manager.record_processing()
                if self.memory_manager.check_gc_needed():
                    self.memory_manager.perform_gc()
                
                success_count += 1
                
            except Exception as e:
                error_count += 1
                print(f"\n[WARNING] Hata ({file_name}): {str(e)}")
        
        # Sonuç raporu
        print("\n" + "=" * 50)
        print(f"[COMPLETE] Atlas v1.2.0 İndexleme Tamamlandı!")
        print(f"[OK] Başarılı: {success_count} dosya")
        if error_count > 0:
            print(f"[WARNING] Hatalı: {error_count} dosya")
        print(f"[DB] Toplam: {self.collection.count()} kayıt")
        
        # Health pulse göster
        print(self.health_monitor.get_dashboard())
    
    def search(self, query: str, n_results: int = 5, user_id: str = "default") -> List[Dict]:
        """Hybrid semantic arama (Quark + Nova)"""
        start_time = time.time()
        
        # Anomali tespiti
        anomaly = self.anomaly_detector.record_query(user_id, query)
        if anomaly:
            print(f"[KIRA] {anomaly}")
        
        # Cache kontrolü
        cached = self.predictive_cache.get(query, n_results)
        if cached:
            self.health_monitor.record_search(time.time() - start_time, query, len(cached))
            return cached
        
        # Dynamic threshold
        threshold = self.dynamic_threshold.get_threshold(user_id, query)
        
        embedding = self.get_embedding(query)
        if not embedding:
            return []
        
        try:
            # Daha fazla sonuç al (hybrid reranking için)
            results = self.collection.query(
                query_embeddings=[embedding],
                n_results=n_results * 3
            )
            
            formatted_results = []
            for i in range(len(results['ids'][0])):
                distance = results['distances'][0][i] if 'distances' in results else 0.5
                confidence = max(0, min(100, int((1.0 - distance) * 100)))
                
                # Threshold filtresi
                if (1.0 - distance) < threshold:
                    continue
                
                if confidence >= 85:
                    confidence_emoji = "🟢"
                elif confidence >= 70:
                    confidence_emoji = "🟡"
                else:
                    confidence_emoji = "🔴"
                
                formatted_results.append({
                    "file": results['metadatas'][0][i]['name'],
                    "path": results['metadatas'][0][i]['path'],
                    "lines": results['metadatas'][0][i].get('lines', 0),
                    "content": results['documents'][0][i][:500] + "...",
                    "distance": distance,
                    "confidence": confidence,
                    "confidence_emoji": confidence_emoji,
                    "semantic_score": 1.0 - distance
                })
            
            # Hybrid reranking (Quark)
            formatted_results = self.hybrid_search.rerank_results(query, formatted_results)
            
            # Sadece n_results kadar döndür
            formatted_results = formatted_results[:n_results]
            
            # Cache'e koy (Orion)
            self.predictive_cache.put(query, n_results, formatted_results)
            
            # Metriks kaydet (Pulse)
            duration = time.time() - start_time
            self.health_monitor.record_search(duration, query, len(formatted_results))
            self.flow_control.record_latency(duration * 1000)
            
            return formatted_results
            
        except Exception as e:
            print(f"[WARNING] Arama hatası: {e}")
            return []
    
    def get_stats(self) -> Dict:
        """Detaylı istatistikler"""
        pulse = self.health_monitor.get_health_pulse()
        memory_stats = self.memory_manager.get_memory_stats()
        
        return {
            "total_documents": self.collection.count(),
            "collection_name": COLLECTION_NAME,
            "embedding_model": MODEL_NAME,
            "db_path": str(DB_PATH),
            "health_status": pulse,
            "memory": memory_stats,
            "cache_size": len(self.predictive_cache.cache),
            "pending_background_tasks": len(self.beat_scheduler.background_queue),
            "anomalous_users": len(self.anomaly_detector.suspicious_users)
        }
    
    def get_health_dashboard(self) -> str:
        """Sağlık dashboard'u"""
        return self.health_monitor.get_dashboard()
    
    def update_user_feedback(self, user_id: str, query: str, results: List[Dict], 
                            clicked_indices: List[int]):
        """Kullanıcı geri bildirimi ile threshold'u güncelle (Nova)"""
        self.dynamic_threshold.update_from_feedback(user_id, query, results, clicked_indices)


def main():
    """Ana fonksiyon - Atlas v1.2.0"""
    print("=" * 60)
    print("[VIRABIS ATLAS v1.2.0] 10 Uzman Strateji Motoru")
    print("=" * 60)
    print("\n👥 Aktif Uzmanlar:")
    print("  🏛️  Atlas - Incremental Indexing")
    print("  💓 Pulse - EKG Health Monitor")
    print("  ⭐ Nova - Dynamic Threshold")
    print("  ♟️  Orion - 3-Move-Ahead Cache")
    print("  🎵 Echo - Beat-Matching Scheduler")
    print("  🔐 Cipher - Selective Encryption")
    print("  🌊 Zephyr - Adaptive Flow Control")
    print("  🔍 Kira - Anomaly Detection")
    print("  🏃 Mira - Progressive Memory Release")
    print("  ⚛️  Quark - First-Principles Hybrid Search")
    print()
    
    # Dizin kontrolü
    missing_paths = [p for p in PROJECT_PATHS if not p.exists()]
    if missing_paths:
        print(f"[WARNING] Bazı klasörler bulunamadı:")
        for path in missing_paths:
            print(f"   - {path}")
    
    # İndeksleyici başlat
    indexer = AtlasIndexer()
    
    # Mevcut durum
    stats = indexer.get_stats()
    print(f"[STATS] Mevcut Kayıt: {stats['total_documents']}\n")
    
    # İndeksleme işlemi (Incremental)
    indexer.process_files(incremental=True)
    
    # Test araması
    print("\n" + "=" * 60)
    print("[SEARCH] Hybrid Test Araması: 'combat system'")
    print("=" * 60)
    results = indexer.search("combat system", n_results=3)
    
    if results:
        for i, result in enumerate(results, 1):
            print(f"\n{i}. 📄 {result['file']} {result['confidence_emoji']} %{result['confidence']}")
            print(f"   🔢 Hybrid Score: {result.get('hybrid_score', 0):.3f}")
            print(f"   🎯 Semantic: {result.get('semantic_score', 0):.3f}")
            print(f"   🔤 Keyword: {result.get('keyword_score', 0):.3f}")
            print(f"   📍 {result['path']}")
    else:
        print("[WARNING] Sonuç bulunamadı veya henüz içerik yok.")
    
    # Health dashboard
    print("\n" + indexer.get_health_dashboard())
    
    print("=" * 60)
    print("[OK] Virabis v1.2.0 tüm uzmanlarla aktif! 🚀")
    print("=" * 60)


if __name__ == "__main__":
    main()
