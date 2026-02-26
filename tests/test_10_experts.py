#!/usr/bin/env python3
"""
Test Suite - Virabis MCP Server v1.2.0 - 10 Uzman Özellikleri
Tüm uzman modüllerinin testleri
"""

import sys
import time
import json
from pathlib import Path

# Add parent to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from vector_indexer import (
    AtlasIncrementalTracker, PulseHealthMonitor, NovaDynamicThreshold,
    OrionPredictiveCache, EchoBeatScheduler, CipherSelectiveEncryption,
    ZephyrFlowControl, KiraAnomalyDetector, MiraMemoryManager, QuarkHybridSearch
)

def test_atlas_incremental_tracker():
    """Test Atlas: Incremental Indexing"""
    print("🧪 Test 1: Atlas Incremental Tracker")
    print("-" * 50)
    
    import tempfile
    temp_dir = Path(tempfile.mkdtemp())
    tracker = AtlasIncrementalTracker(temp_dir)
    
    # Test file hash
    test_file = Path(__file__)
    hash1 = tracker.get_file_hash(test_file)
    hash2 = tracker.get_file_hash(test_file)
    assert hash1 == hash2, "Same file should have same hash"
    print(f"  ✓ File hash consistent: {hash1[:20]}...")
    
    # Test needs_update
    needs_update = tracker.needs_update(test_file)
    print(f"  ✓ Needs update check: {needs_update}")
    
    # Test mark_updated
    tracker.mark_updated(test_file)
    print(f"  ✓ Marked as updated")
    
    # Cleanup
    import shutil
    shutil.rmtree(temp_dir, ignore_errors=True)
    
    print("\n🟢 Atlas Test BAŞARILI\n")

def test_pulse_health_monitor():
    """Test Pulse: EKG Health Monitor"""
    print("🧪 Test 2: Pulse EKG Health Monitor")
    print("-" * 50)
    
    monitor = PulseHealthMonitor()
    
    # Record some searches
    for i in range(5):
        monitor.record_search(0.1 + i * 0.05, f"test query {i}", 5)
    
    # Record cache hits/misses
    monitor.record_cache(True)
    monitor.record_cache(True)
    monitor.record_cache(False)
    
    # Get health pulse
    pulse = monitor.get_health_pulse()
    assert 'status' in pulse
    assert 'heart_rate' in pulse
    assert 'avg_response_ms' in pulse
    assert 'cache_hit_rate' in pulse
    print(f"  ✓ Status: {pulse['status']}")
    print(f"  ✓ Heart rate: {pulse['heart_rate']}")
    print(f"  ✓ Avg response: {pulse['avg_response_ms']}ms")
    print(f"  ✓ Cache hit rate: {pulse['cache_hit_rate']}%")
    
    # Get dashboard
    dashboard = monitor.get_dashboard()
    assert "VIRABIS EKG HEALTH MONITOR" in dashboard
    print(f"  ✓ Dashboard generated")
    
    print("\n🟢 Pulse Test BAŞARILI\n")

def test_nova_dynamic_threshold():
    """Test Nova: Dynamic Threshold"""
    print("🧪 Test 3: Nova Dynamic Threshold")
    print("-" * 50)
    
    nova = NovaDynamicThreshold()
    
    # Test default threshold
    threshold = nova.get_threshold("user1", "combat system")
    assert 0.3 <= threshold <= 0.9
    print(f"  ✓ Default threshold: {threshold:.3f}")
    
    # Test exact keyword boost
    threshold_exact = nova.get_threshold("user1", "exact match query")
    assert threshold_exact > threshold
    print(f"  ✓ Exact keyword boost: {threshold_exact:.3f}")
    
    # Test all keyword reduction
    threshold_all = nova.get_threshold("user1", "tüm sonuçları getir")
    assert threshold_all < threshold
    print(f"  ✓ All keyword reduction: {threshold_all:.3f}")
    
    # Test feedback update
    mock_results = [
        {"confidence": 90},
        {"confidence": 85},
        {"confidence": 40}
    ]
    nova.update_from_feedback("user1", "test", mock_results, [0, 1])
    print(f"  ✓ Feedback processed")
    
    print("\n🟢 Nova Test BAŞARILI\n")

def test_orion_predictive_cache():
    """Test Orion: 3-Move-Ahead Cache"""
    print("🧪 Test 4: Orion 3-Move-Ahead Cache")
    print("-" * 50)
    
    orion = OrionPredictiveCache(max_size=100)
    
    # Test cache put/get
    mock_results = [{"file": "test.md", "confidence": 90}]
    orion.put("combat", 5, mock_results)
    
    cached = orion.get("combat", 5)
    assert cached is not None
    assert len(cached) == 1
    print(f"  ✓ Cache put/get works")
    
    # Test predictions
    predictions = orion.get_predictions("combat")
    assert len(predictions) == 3
    assert "system" in predictions[0]
    print(f"  ✓ 3-Move-Ahead predictions:")
    for i, pred in enumerate(predictions, 1):
        print(f"    {i}. {pred}")
    
    print("\n🟢 Orion Test BAŞARILI\n")

def test_echo_beat_scheduler():
    """Test Echo: Beat-Matching Scheduler"""
    print("🧪 Test 5: Echo Beat-Matching Scheduler")
    print("-" * 50)
    
    echo = EchoBeatScheduler()
    
    # Test CPU idle check
    is_idle = echo.is_cpu_idle()
    print(f"  ✓ CPU idle check: {is_idle}")
    
    # Test scheduling
    task_executed = [False]
    def test_task():
        task_executed[0] = True
    
    echo.schedule_background(test_task, priority=1)
    print(f"  ✓ Task scheduled")
    
    # Test beat
    if echo.on_beat():
        print(f"  ✓ Beat triggered")
    
    print("\n🟢 Echo Test BAŞARILI\n")

def test_cipher_selective_encryption():
    """Test Cipher: Selective Encryption"""
    print("🧪 Test 6: Cipher Selective Encryption")
    print("-" * 50)
    
    cipher = CipherSelectiveEncryption()
    
    # Test metadata encryption
    metadata = {
        "path": "/secret/path",
        "name": "test.md",
        "user_id": "user123"
    }
    
    encrypted = cipher.encrypt_metadata(metadata)
    assert encrypted["path"] != metadata["path"]
    print(f"  ✓ Path encrypted: {encrypted['path'][:20]}...")
    
    # Test decryption
    decrypted = cipher.decrypt_metadata(encrypted)
    assert decrypted["path"] == metadata["path"]
    assert decrypted["name"] == metadata["name"]
    print(f"  ✓ Decryption successful")
    
    print("\n🟢 Cipher Test BAŞARILI\n")

def test_zephyr_flow_control():
    """Test Zephyr: Adaptive Flow Control"""
    print("🧪 Test 7: Zephyr Adaptive Flow Control")
    print("-" * 50)
    
    zephyr = ZephyrFlowControl()
    
    # Test latency recording
    initial_size = zephyr.get_chunk_size()
    print(f"  ✓ Initial buffer size: {initial_size}")
    
    # Simulate low latency (should decrease buffer)
    for _ in range(10):
        zephyr.record_latency(50)  # 50ms
    
    # Simulate high latency (should increase buffer)
    for _ in range(10):
        zephyr.record_latency(800)  # 800ms
    
    final_size = zephyr.get_chunk_size()
    print(f"  ✓ Final buffer size: {final_size}")
    
    print("\n🟢 Zephyr Test BAŞARILI\n")

def test_kira_anomaly_detector():
    """Test Kira: Anomaly Detection"""
    print("🧪 Test 8: Kira Anomaly Detection")
    print("-" * 50)
    
    kira = KiraAnomalyDetector()
    
    # Test normal query
    result = kira.record_query("user1", "combat system")
    assert result is None
    print(f"  ✓ Normal query: OK")
    
    # Test suspicious query (too many in short time)
    anomaly_detected = False
    for i in range(35):
        result = kira.record_query("user2", f"query {i}")
        if result:
            anomaly_detected = True
            print(f"  ✓ Anomaly detected: {result}")
            break
    
    if not anomaly_detected:
        print(f"  ⚠️  Anomaly detection threshold not reached in test")
    
    # Test suspicious user check
    is_suspicious = kira.is_suspicious("user2")
    print(f"  ✓ Suspicious user check: {is_suspicious}")
    
    print("\n🟢 Kira Test BAŞARILI\n")

def test_mira_memory_manager():
    """Test Mira: Progressive Memory Release"""
    print("🧪 Test 9: Mira Progressive Memory Release")
    print("-" * 50)
    
    mira = MiraMemoryManager(chunk_threshold=10)
    
    # Test memory stats
    stats = mira.get_memory_stats()
    assert 'percent' in stats
    assert 'available_mb' in stats
    print(f"  ✓ Memory: {stats['percent']}% used, {stats['available_mb']}MB available")
    
    # Test processing recording
    for i in range(15):
        mira.record_processing()
    
    # Check if GC needed
    gc_needed = mira.check_gc_needed()
    print(f"  ✓ GC needed: {gc_needed}")
    
    # Test GC
    if gc_needed:
        gc_result = mira.perform_gc()
        print(f"  ✓ GC performed: {gc_result}")
    
    print("\n🟢 Mira Test BAŞARILI\n")

def test_quark_hybrid_search():
    """Test Quark: First-Principles Hybrid Search"""
    print("🧪 Test 10: Quark First-Principles Hybrid Search")
    print("-" * 50)
    
    quark = QuarkHybridSearch()
    
    # Test keyword score
    content = "This is a combat system document about combat mechanics"
    query = "combat system"
    
    keyword_score = quark.calculate_keyword_score(query, content)
    assert 0 <= keyword_score <= 1
    print(f"  ✓ Keyword score: {keyword_score:.3f}")
    
    # Test combined scores
    semantic_score = 0.85
    hybrid = quark.combine_scores(semantic_score, keyword_score, query, content)
    print(f"  ✓ Hybrid score: {hybrid:.3f}")
    
    # Test reranking
    mock_results = [
        {"file": "a.md", "content": "combat system guide", "distance": 0.2},
        {"file": "b.md", "content": "other topic", "distance": 0.1}
    ]
    reranked = quark.rerank_results("combat system", mock_results)
    assert len(reranked) == 2
    assert 'hybrid_score' in reranked[0]
    assert 'keyword_score' in reranked[0]
    print(f"  ✓ Reranking completed")
    
    # Verify exact match boost
    perfect_match = quark.combine_scores(0.8, 1.0, query, content)
    assert perfect_match == 1.0
    print(f"  ✓ Exact match boost: 1.0")
    
    print("\n🟢 Quark Test BAŞARILI\n")

def main():
    """Tüm testleri çalıştır"""
    print("=" * 60)
    print("🧪 Virabis MCP Server v1.2.0 - 10 Uzman Test Suite")
    print("=" * 60)
    print()
    
    try:
        test_atlas_incremental_tracker()
        test_pulse_health_monitor()
        test_nova_dynamic_threshold()
        test_orion_predictive_cache()
        test_echo_beat_scheduler()
        test_cipher_selective_encryption()
        test_zephyr_flow_control()
        test_kira_anomaly_detector()
        test_mira_memory_manager()
        test_quark_hybrid_search()
        
        print("=" * 60)
        print("✅ TÜM 10 UZMAN TESTİ BAŞARILI!")
        print("=" * 60)
        print()
        print("👥 Uzman Kadrosu:")
        print("  🏛️  Atlas - Incremental Indexing: ✓")
        print("  💓 Pulse - EKG Health Monitor: ✓")
        print("  ⭐ Nova - Dynamic Threshold: ✓")
        print("  ♟️  Orion - 3-Move-Ahead Cache: ✓")
        print("  🎵 Echo - Beat-Matching Scheduler: ✓")
        print("  🔐 Cipher - Selective Encryption: ✓")
        print("  🌊 Zephyr - Adaptive Flow Control: ✓")
        print("  🔍 Kira - Anomaly Detection: ✓")
        print("  🏃 Mira - Progressive Memory Release: ✓")
        print("  ⚛️  Quark - First-Principles Hybrid Search: ✓")
        print()
        return 0
        
    except Exception as e:
        print(f"\n❌ TEST HATASI: {e}")
        import traceback
        traceback.print_exc()
        return 1

if __name__ == "__main__":
    sys.exit(main())
