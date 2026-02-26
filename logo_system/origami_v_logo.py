"""
Virabis Origami-V Logo System v1.0
Aeon (SVG Optimizasyon + Origami) - Tek Path, 3 Katlama Seviyesi

VRAM Usage:
- Level 3 (Full): ~0.5MB
- Level 2 (Half): ~0.2MB  
- Level 1 (Minimal): ~0.05MB

Feature: Progressive disclosure based on VRAM availability
"""

import psutil
from pathlib import Path
from typing import Dict, Literal

class OrigamiVLogo:
    """Origami folding logo - 3 levels in one SVG"""
    
    def __init__(self):
        self.levels = {
            1: self._get_minimal_svg(),    # Just "V" - 0.05MB
            2: self._get_half_svg(),       # V + Virabis text - 0.2MB
            3: self._get_full_svg()        # Full detail with glow - 0.5MB
        }
    
    def _get_minimal_svg(self) -> str:
        """Level 1: Minimal - Just the V symbol (0.05MB VRAM)"""
        return '''<?xml version="1.0" encoding="UTF-8"?>
<svg width="64" height="64" viewBox="0 0 64 64" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="vGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#1A237E"/>
      <stop offset="100%" style="stop-color:#00E5FF"/>
    </linearGradient>
  </defs>
  <!-- Origami V - Minimal fold -->
  <path d="M32 8 L56 48 L44 48 L32 28 L20 48 L8 48 Z" 
        fill="url(#vGrad)" stroke="#FFD700" stroke-width="1"/>
  <!-- Fold lines (subtle) -->
  <line x1="32" y1="8" x2="32" y2="28" stroke="rgba(255,255,255,0.3)" stroke-width="0.5"/>
  <line x1="20" y1="48" x2="32" y2="28" stroke="rgba(0,0,0,0.2)" stroke-width="0.5"/>
  <line x1="44" y1="48" x2="32" y2="28" stroke="rgba(0,0,0,0.2)" stroke-width="0.5"/>
</svg>'''
    
    def _get_half_svg(self) -> str:
        """Level 2: Half-folded - V + Text (0.2MB VRAM)"""
        return '''<?xml version="1.0" encoding="UTF-8"?>
<svg width="256" height="128" viewBox="0 0 256 128" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="vGrad2" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#1A237E"/>
      <stop offset="50%" style="stop-color:#3949AB"/>
      <stop offset="100%" style="stop-color:#00E5FF"/>
    </linearGradient>
    <filter id="softGlow">
      <feGaussianBlur stdDeviation="2" result="coloredBlur"/>
      <feMerge>
        <feMergeNode in="coloredBlur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
  </defs>
  <!-- V Symbol with soft glow -->
  <g transform="translate(20, 20)" filter="url(#softGlow)">
    <path d="M48 8 L88 72 L72 72 L48 32 L24 72 L8 72 Z" 
          fill="url(#vGrad2)" stroke="#FFD700" stroke-width="2"/>
    <!-- Fold shadows -->
    <path d="M48 8 L48 32" stroke="rgba(255,255,255,0.4)" stroke-width="1"/>
    <path d="M24 72 L48 32 L72 72" fill="none" stroke="rgba(0,0,0,0.15)" stroke-width="1"/>
  </g>
  <!-- Text: Virabis -->
  <text x="110" y="55" font-family="Segoe UI, Arial, sans-serif" font-size="32" 
        font-weight="bold" fill="#1A237E" letter-spacing="2">Virabis</text>
  <text x="110" y="75" font-family="Segoe UI, Arial, sans-serif" font-size="12" 
        fill="#00E5FF" letter-spacing="3">MCP SERVER</text>
</svg>'''
    
    def _get_full_svg(self) -> str:
        """Level 3: Full unfold - All details (0.5MB VRAM)"""
        return '''<?xml version="1.0" encoding="UTF-8"?>
<svg width="512" height="256" viewBox="0 0 512 256" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <!-- Complex gradient -->
    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#0D1642"/>
      <stop offset="50%" style="stop-color:#1A237E"/>
      <stop offset="100%" style="stop-color:#00B8D4"/>
    </linearGradient>
    <linearGradient id="vGradFull" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#1A237E"/>
      <stop offset="30%" style="stop-color:#3949AB"/>
      <stop offset="60%" style="stop-color:#00E5FF"/>
      <stop offset="100%" style="stop-color:#FFD700"/>
    </linearGradient>
    <!-- Glow filter -->
    <filter id="strongGlow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="4" result="coloredBlur"/>
      <feMerge>
        <feMergeNode in="coloredBlur"/>
        <feMergeNode in="coloredBlur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
    <!-- Origami shadow -->
    <filter id="paperShadow" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="2" dy="4" stdDeviation="3" flood-color="rgba(0,0,0,0.3)"/>
    </filter>
  </defs>
  
  <!-- Background panel -->
  <rect x="0" y="0" width="512" height="256" rx="20" fill="url(#bgGrad)"/>
  
  <!-- Origami V Symbol with all folds -->
  <g transform="translate(60, 40)" filter="url(#paperShadow)">
    <!-- Main V shape with gradient -->
    <path d="M96 16 L176 144 L144 144 L96 64 L48 144 L16 144 Z" 
          fill="url(#vGradFull)" filter="url(#strongGlow)"/>
    
    <!-- Fold lines (origami creases) -->
    <g opacity="0.6">
      <!-- Center fold -->
      <line x1="96" y1="16" x2="96" y2="64" 
            stroke="white" stroke-width="2" stroke-linecap="round"/>
      <!-- Left wing fold -->
      <line x1="48" y1="144" x2="96" y2="64" 
            stroke="rgba(0,0,0,0.3)" stroke-width="1.5"/>
      <!-- Right wing fold -->
      <line x1="144" y1="144" x2="96" y2="64" 
            stroke="rgba(0,0,0,0.3)" stroke-width="1.5"/>
      <!-- Highlight fold -->
      <line x1="96" y1="16" x2="72" y2="80" 
            stroke="rgba(255,215,0,0.5)" stroke-width="1"/>
    </g>
    
    <!-- Gold accent on edges -->
    <path d="M96 16 L176 144 L168 144 L96 32 L24 144 L16 144 Z" 
          fill="none" stroke="#FFD700" stroke-width="1" opacity="0.8"/>
  </g>
  
  <!-- Brand text -->
  <g transform="translate(260, 100)">
    <text font-family="Segoe UI, Arial, sans-serif" font-weight="bold" 
          fill="white" letter-spacing="3">
      <tspan x="0" y="0" font-size="56" fill="url(#vGradFull)">Virabis</tspan>
      <tspan x="0" y="35" font-size="20" fill="#00E5FF">DESIGN MCP SERVER</tspan>
    </text>
  </g>
  
  <!-- Version badge -->
  <g transform="translate(420, 200)">
    <rect x="0" y="0" width="72" height="28" rx="14" fill="rgba(255,215,0,0.2)" 
          stroke="#FFD700" stroke-width="1"/>
    <text x="36" y="19" font-family="monospace" font-size="12" 
          fill="#FFD700" text-anchor="middle">v1.2.0</text>
  </g>
  
  <!-- 10 experts indicator (micro dots) -->
  <g transform="translate(260, 170)" opacity="0.6">
    <circle cx="0" cy="0" r="3" fill="#FFD700"/>
    <circle cx="10" cy="0" r="3" fill="#FFD700"/>
    <circle cx="20" cy="0" r="3" fill="#FFD700"/>
    <circle cx="30" cy="0" r="3" fill="#FFD700"/>
    <circle cx="40" cy="0" r="3" fill="#FFD700"/>
    <circle cx="50" cy="0" r="3" fill="#00E5FF"/>
    <circle cx="60" cy="0" r="3" fill="#00E5FF"/>
    <circle cx="70" cy="0" r="3" fill="#00E5FF"/>
    <circle cx="80" cy="0" r="3" fill="#00E5FF"/>
    <circle cx="90" cy="0" r="3" fill="#00E5FF"/>
  </g>
</svg>'''
    
    def detect_vram_level(self) -> Literal[1, 2, 3]:
        """Byte (VRAM Mimarı): VRAM'e göre seviye belirle"""
        try:
            # GPU memory detection (if available)
            import GPUtil
            gpus = GPUtil.getGPUs()
            if gpus:
                vram_mb = gpus[0].memoryTotal
            else:
                # Fallback to system RAM as proxy
                vram_mb = psutil.virtual_memory().total / (1024 * 1024) * 0.1  # Estimate
        except:
            # Ultimate fallback
            vram_mb = 2048  # Assume 2GB
        
        # Origami folding decision
        if vram_mb >= 6144:  # 6GB+
            return 3  # Full unfold
        elif vram_mb >= 2048:  # 2GB+
            return 2  # Half fold
        else:
            return 1  # Minimal fold
    
    def get_logo(self, level: Literal[1, 2, 3] = None) -> str:
        """Get SVG logo for specified level (auto-detect if not specified)"""
        if level is None:
            level = self.detect_vram_level()
        return self.levels.get(level, self.levels[1])
    
    def save_logo_files(self, output_dir: Path = None):
        """Save all 3 levels as separate files"""
        if output_dir is None:
            output_dir = Path(__file__).parent / "logo_assets"
        output_dir.mkdir(exist_ok=True)
        
        for level, svg_content in self.levels.items():
            file_path = output_dir / f"virabis_logo_L{level}.svg"
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(svg_content)
            print(f"[AEON] Saved: {file_path} (Level {level})")
        
        # Save manifest
        manifest = {
            "name": "Virabis Origami-V Logo",
            "version": "1.0",
            "levels": {
                "1": {"name": "Minimal", "vram_kb": 50, "size": "64x64"},
                "2": {"name": "Half", "vram_kb": 200, "size": "256x128"},
                "3": {"name": "Full", "vram_kb": 500, "size": "512x256"}
            },
            "colors": {
                "primary": "#1A237E",
                "secondary": "#00E5FF",
                "accent": "#FFD700"
            }
        }
        import json
        with open(output_dir / "logo_manifest.json", 'w') as f:
            json.dump(manifest, f, indent=2)
        
        return output_dir


# ASCII fallback (Jolt)
ASCII_LOGO = """
    ╲  ╱
     ╲╱
      ╲╱
   VIRABIS
   MCP v1.2
"""

if __name__ == "__main__":
    print("=" * 60)
    print("🎨 Virabis Origami-V Logo System")
    print("   Aeon - SVG Optimizasyon + Origami Sanatçısı")
    print("=" * 60)
    
    logo_system = OrigamiVLogo()
    
    # Auto-detect and show current level
    detected_level = logo_system.detect_vram_level()
    print(f"\n[BYTE] VRAM Detection: Level {detected_level}")
    print(f"[AEON] Loading appropriate fold level...\n")
    
    # Save all versions
    output = logo_system.save_logo_files()
    print(f"\n✅ All logo assets saved to: {output}")
    
    # Show ASCII fallback
    print("\n[JOLT] ASCII Fallback ready:")
    print(ASCII_LOGO)
