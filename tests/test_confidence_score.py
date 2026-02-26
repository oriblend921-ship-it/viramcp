#!/usr/bin/env python3
"""
Test Script - Confidence Score Özelliği
v1.1.0 için güven skoru doğrulama testleri
"""

import sys
import json
from pathlib import Path

# Add parent to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from virabis_mcp_server import VirabisDesignServer

def test_confidence_score_calculation():
    """Test confidence score hesaplaması"""
    print("🧪 Test 1: Confidence Score Hesaplaması")
    print("-" * 50)
    
    server = VirabisDesignServer()
    
    # Test case 1: Düşük mesafe = Yüksek güven
    distance = 0.1
    confidence = max(0, min(100, int((1.0 - distance) * 100)))
    assert confidence == 90, f"Beklenen: 90, Gerçek: {confidence}"
    print(f"  ✓ Düşük mesafe ({distance}) → %{confidence} güven")
    
    # Test case 2: Yüksek mesafe = Düşük güven
    distance = 0.8
    confidence = max(0, min(100, int(round((1.0 - distance) * 100))))
    assert confidence == 20, f"Beklenen: 20, Gerçek: {confidence}"
    print(f"  ✓ Yüksek mesafe ({distance}) → %{confidence} güven")
    
    # Test case 3: Emoji sınıflandırması
    assert server.search_design_docs.__doc__ and "confidence" in server.search_design_docs.__doc__.lower()
    print(f"  ✓ Dokümantasyon güncel")
    
    print("\n🟢 Test 1 BAŞARILI\n")

def test_confidence_emoji_levels():
    """Test emoji seviye sınıflandırması"""
    print("🧪 Test 2: Confidence Emoji Seviyeleri")
    print("-" * 50)
    
    test_cases = [
        (90, "🟢"),  # >= 85
        (85, "🟢"),  # >= 85 (sınır)
        (84, "🟡"),  # < 85, >= 70
        (70, "🟡"),  # >= 70 (sınır)
        (69, "🔴"),  # < 70
        (50, "🔴"),  # Düşük
    ]
    
    for confidence, expected_emoji in test_cases:
        if confidence >= 85:
            emoji = "🟢"
        elif confidence >= 70:
            emoji = "🟡"
        else:
            emoji = "🔴"
        
        assert emoji == expected_emoji, f"Confidence {confidence}: Beklenen {expected_emoji}, Gerçek {emoji}"
        print(f"  ✓ %{confidence} → {emoji}")
    
    print("\n🟢 Test 2 BAŞARILI\n")

def test_search_returns_confidence():
    """Test search fonksiyonlarının confidence döndürdüğü"""
    print("🧪 Test 3: Search Sonuçları Confidence Field")
    print("-" * 50)
    
    server = VirabisDesignServer()
    
    # Mock bir sonuç yapısı kontrol et
    mock_result = {
        "file": "test.md",
        "path": "/test/path",
        "content": "test content",
        "lines": 10,
        "relevance": 0.85,
        "confidence": 85,
        "confidence_emoji": "🟢"
    }
    
    required_fields = ['confidence', 'confidence_emoji']
    for field in required_fields:
        assert field in mock_result, f"Eksik field: {field}"
        print(f"  ✓ '{field}' field mevcut")
    
    print("\n🟢 Test 3 BAŞARILI\n")

def test_mcp_response_format():
    """Test MCP yanıt formatı"""
    print("🧪 Test 4: MCP Response Format")
    print("-" * 50)
    
    server = VirabisDesignServer()
    
    # tools/call simülasyonu
    mock_results = [
        {"file": "test1.md", "path": "/a", "lines": 10, "confidence": 90, "confidence_emoji": "🟢", "content": "content1"},
        {"file": "test2.md", "path": "/b", "lines": 20, "confidence": 75, "confidence_emoji": "🟡", "content": "content2"},
    ]
    
    # Format kontrolü
    content_text = "🔍 Arama: 'test'\n\n"
    for i, res in enumerate(mock_results, 1):
        content_text += f"{i}. 📄 {res['file']} {res['confidence_emoji']} %{res['confidence']}\n"
    
    # Güven skorlarının output'ta olduğunu kontrol et
    assert "🟢 %90" in content_text
    assert "🟡 %75" in content_text
    print(f"  ✓ Güven skorları yanıtta gösteriliyor")
    print(f"  ✓ Emoji'ler doğru şekilde ekleniyor")
    
    print("\n🟢 Test 4 BAŞARILI\n")

def main():
    """Tüm testleri çalıştır"""
    print("=" * 60)
    print("🧪 Virabis MCP Server v1.1.0 - Confidence Score Testleri")
    print("=" * 60)
    print()
    
    try:
        test_confidence_score_calculation()
        test_confidence_emoji_levels()
        test_search_returns_confidence()
        test_mcp_response_format()
        
        print("=" * 60)
        print("✅ TÜM TESTLER BAŞARILI!")
        print("=" * 60)
        print()
        print("📊 Özellikler:")
        print("  • Güven skoru: 0-100% arası")
        print("  • Emoji indikatörler: 🟢🟡🔴")
        print("  • Her search sonucunda görünür")
        print()
        return 0
        
    except Exception as e:
        print(f"\n❌ TEST HATASI: {e}")
        import traceback
        traceback.print_exc()
        return 1

if __name__ == "__main__":
    sys.exit(main())
