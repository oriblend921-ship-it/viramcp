"""
Virabis Pulse-Sync System v1.0
Echo (Shader Programcı + DJ) + Ion (GPU Profiling + Kondisyon Antrenörü)
Logo nabzı = Sistem sağlığı

Sistem Durumu → Logo Davranışı:
💓 Sağlıklı: Yavaş pulse (1 bpm), mavi glow, normal tempo
⚠️ Yorgun: Hızlı pulse (2 bpm), sarı glow, hafif shake
🚨 Kritik: Hızlı çarpıntı (4 bpm), kırmızı glow + shake + alert

GPU Temperature Monitoring:
<60°C: Full effects
60-80°C: Reduced effects
>80°C: Static only (cooldown mode)
"""

import time
import psutil
from enum import Enum
from dataclasses import dataclass
from typing import Optional, Callable
from pathlib import Path

class SystemHealth(Enum):
    """Health states matching Pulse Health Monitor"""
    HEALTHY = "💓 Sağlıklı"
    TIRED = "⚠️ Yorgun"
    CRITICAL = "🚨 Kritik"

@dataclass
class PulseConfig:
    """Configuration for logo pulse behavior"""
    healthy_bpm: float = 1.0      # 1 beat per minute
    tired_bpm: float = 2.0        # 2 beats per minute
    critical_bpm: float = 4.0     # 4 beats per minute
    
    # Temperature thresholds (Celsius)
    temp_cool: float = 60.0
    temp_warm: float = 80.0
    temp_hot: float = 90.0
    
    # Visual intensities (0-1)
    glow_intensity_healthy: float = 0.8
    glow_intensity_tired: float = 0.5
    glow_intensity_critical: float = 1.0
    
    # Colors (hex)
    color_healthy: str = "#00E5FF"    # Cyan
    color_tired: str = "#FFD700"      # Gold/Yellow
    color_critical: str = "#FF1744"   # Red

class PulseSyncEngine:
    """Echo + Ion: Beat-matched logo pulse synced to system health"""
    
    def __init__(self, config: PulseConfig = None):
        self.config = config or PulseConfig()
        self.current_health = SystemHealth.HEALTHY
        self.gpu_temp = 0.0
        self.pulse_start_time = time.time()
        self.last_beat_time = self.pulse_start_time
        self.beat_count = 0
        self.callbacks: list[Callable] = []
        
        # Shader uniforms (simulated)
        self.shader_uniforms = {
            "pulse_speed": 1.0,
            "glow_intensity": 0.8,
            "base_color": self.config.color_healthy,
            "shake_amount": 0.0,
            "time": 0.0
        }
    
    def on_pulse(self, callback: Callable):
        """Register callback for each pulse beat"""
        self.callbacks.append(callback)
        return self
    
    def detect_system_health(self) -> SystemHealth:
        """Ion: Detect system health from various metrics"""
        try:
            # CPU usage
            cpu_percent = psutil.cpu_percent(interval=0.1)
            
            # Memory usage
            memory = psutil.virtual_memory()
            mem_percent = memory.percent
            
            # Try to get GPU temperature (if available)
            gpu_temp = self._get_gpu_temperature()
            self.gpu_temp = gpu_temp
            
            # Determine health state
            if (cpu_percent > 95 or mem_percent > 90 or gpu_temp > self.config.temp_hot):
                return SystemHealth.CRITICAL
            elif (cpu_percent > 80 or mem_percent > 75 or gpu_temp > self.config.temp_warm):
                return SystemHealth.TIRED
            else:
                return SystemHealth.HEALTHY
                
        except Exception as e:
            print(f"[ION] Health detection error: {e}")
            return SystemHealth.HEALTHY  # Default to healthy on error
    
    def _get_gpu_temperature(self) -> float:
        """Try to get GPU temperature from various sources"""
        try:
            # Try GPUtil
            import GPUtil
            gpus = GPUtil.getGPUs()
            if gpus:
                return gpus[0].temperature
        except:
            pass
        
        try:
            # Try nvidia-smi
            import subprocess
            result = subprocess.run(
                ['nvidia-smi', '--query-gpu=temperature.gpu', '--format=csv,noheader'],
                capture_output=True, text=True, timeout=2
            )
            if result.returncode == 0:
                return float(result.stdout.strip())
        except:
            pass
        
        # Fallback: estimate from CPU temp
        try:
            temps = psutil.sensors_temperatures()
            if temps:
                for name, entries in temps.items():
                    for entry in entries:
                        if 'core' in entry.label.lower() or name in ['coretemp', 'cpu_thermal']:
                            return entry.current + 10  # GPU is typically hotter
        except:
            pass
        
        return 45.0  # Assume cool if can't detect
    
    def update_pulse_params(self, health: SystemHealth):
        """Echo: Update shader parameters based on health state"""
        self.current_health = health
        
        if health == SystemHealth.HEALTHY:
            self.shader_uniforms.update({
                "pulse_speed": self.config.healthy_bpm / 60.0,  # bpm to Hz
                "glow_intensity": self.config.glow_intensity_healthy,
                "base_color": self.config.color_healthy,
                "shake_amount": 0.0
            })
            
        elif health == SystemHealth.TIRED:
            self.shader_uniforms.update({
                "pulse_speed": self.config.tired_bpm / 60.0,
                "glow_intensity": self.config.glow_intensity_tired,
                "base_color": self.config.color_tired,
                "shake_amount": 0.02  # Subtle shake
            })
            
        else:  # CRITICAL
            self.shader_uniforms.update({
                "pulse_speed": self.config.critical_bpm / 60.0,
                "glow_intensity": self.config.glow_intensity_critical,
                "base_color": self.config.color_critical,
                "shake_amount": 0.05  # Noticeable shake
            })
    
    def get_current_beat(self) -> dict:
        """Get current pulse beat data"""
        now = time.time()
        elapsed = now - self.pulse_start_time
        
        # Calculate beat phase (0-1)
        pulse_period = 1.0 / self.shader_uniforms["pulse_speed"] if self.shader_uniforms["pulse_speed"] > 0 else 1.0
        phase = (elapsed % pulse_period) / pulse_period
        
        # Beat shape: smooth sine wave with sharp attack
        beat_shape = self._calculate_beat_shape(phase)
        
        return {
            "health": self.current_health.value,
            "gpu_temp": self.gpu_temp,
            "pulse_speed": self.shader_uniforms["pulse_speed"],
            "glow_intensity": self.shader_uniforms["glow_intensity"] * beat_shape,
            "base_color": self.shader_uniforms["base_color"],
            "shake_amount": self.shader_uniforms["shake_amount"],
            "beat_phase": phase,
            "beat_shape": beat_shape,
            "timestamp": now
        }
    
    def _calculate_beat_shape(self, phase: float) -> float:
        """
        Calculate beat shape: sharp attack, slow decay
        Like a heartbeat: lub-DUB
        """
        # Heartbeat-like shape
        if phase < 0.3:  # Attack
            return phase / 0.3
        elif phase < 0.5:  # Sustain
            return 1.0
        else:  # Decay
            return max(0.0, 1.0 - (phase - 0.5) / 0.5)
    
    def generate_glsl_shader(self) -> str:
        """Generate GLSL shader code for logo pulse effect"""
        glsl = f"""
// Virabis Pulse-Sync Shader v1.0
// Echo (Shader Programmer + DJ)

uniform float u_time;
uniform float u_pulse_speed;
uniform float u_glow_intensity;
uniform vec3 u_base_color;
uniform float u_shake_amount;
uniform vec2 u_resolution;

varying vec2 v_uv;

// Beat calculation
float getBeat(float time, float speed) {{
    float period = 1.0 / speed;
    float phase = mod(time, period) / period;
    
    // Heartbeat shape
    if (phase < 0.3) return phase / 0.3;
    else if (phase < 0.5) return 1.0;
    else return max(0.0, 1.0 - (phase - 0.5) / 0.5);
}}

// Glow effect
vec3 applyGlow(vec3 color, float intensity, float beat) {{
    vec3 glow = color * intensity * beat;
    return color + glow * 0.5;
}}

// Shake effect for critical state
vec2 applyShake(vec2 uv, float amount, float time) {{
    float shake_x = sin(time * 50.0) * amount;
    float shake_y = cos(time * 43.0) * amount;
    return uv + vec2(shake_x, shake_y);
}}

void main() {{
    vec2 uv = v_uv;
    
    // Apply shake if critical
    uv = applyShake(uv, u_shake_amount, u_time);
    
    // Calculate beat
    float beat = getBeat(u_time, u_pulse_speed);
    
    // Base logo color
    vec3 color = u_base_color;
    
    // Apply pulse glow
    color = applyGlow(color, u_glow_intensity, beat);
    
    // Add gradient variation based on beat
    color = mix(color, color * 1.2, beat * 0.3);
    
    gl_FragColor = vec4(color, 1.0);
}}
"""
        return glsl
    
    def generate_css_animation(self) -> str:
        """Generate CSS animation for non-GPU fallback"""
        bpm = self.shader_uniforms["pulse_speed"] * 60
        duration = 60.0 / bpm  # seconds per beat
        
        css = f"""
/* Virabis Pulse-Sync CSS Animation */
/* Generated for health state: {self.current_health.name} */

@keyframes logo-pulse {{
    0% {{ transform: scale(1.0); filter: brightness(1.0); }}
    30% {{ transform: scale(1.05); filter: brightness(1.2); }}
    50% {{ transform: scale(1.05); filter: brightness(1.2); }}
    100% {{ transform: scale(1.0); filter: brightness(1.0); }}
}}

@keyframes logo-shake {{
    0%, 100% {{ transform: translateX(0); }}
    25% {{ transform: translateX(-2px); }}
    75% {{ transform: translateX(2px); }}
}}

.logo-pulse-sync {{
    animation: logo-pulse {duration:.2f}s ease-in-out infinite;
    color: {self.shader_uniforms['base_color']};
    text-shadow: 0 0 10px {self.shader_uniforms['base_color']};
}}

.logo-pulse-sync.critical {{
    animation: logo-pulse {duration:.2f}s ease-in-out infinite,
               logo-shake 0.1s ease-in-out infinite;
    color: {self.config.color_critical};
    text-shadow: 0 0 20px {self.config.color_critical};
}}
"""
        return css
    
    def save_shader(self, output_dir: Path = None) -> Path:
        """Save generated shader to file"""
        if output_dir is None:
            output_dir = Path(__file__).parent / "logo_assets"
        output_dir.mkdir(exist_ok=True)
        
        shader_path = output_dir / "logo_pulse.glsl"
        with open(shader_path, 'w') as f:
            f.write(self.generate_glsl_shader())
        
        css_path = output_dir / "logo_pulse.css"
        with open(css_path, 'w') as f:
            f.write(self.generate_css_animation())
        
        print(f"[ECHO] Shader saved: {shader_path}")
        print(f"[ECHO] CSS saved: {css_path}")
        
        return output_dir


class LogoPulseMonitor:
    """High-level monitor that continuously syncs logo to system health"""
    
    def __init__(self, update_interval: float = 5.0):
        self.engine = PulseSyncEngine()
        self.update_interval = update_interval
        self.running = False
        self.last_update = 0
    
    def start_monitoring(self):
        """Start continuous health monitoring"""
        self.running = True
        print("\n" + "=" * 60)
        print("💓 Pulse-Sync Monitor Started")
        print("   Logo will pulse with system health")
        print("=" * 60)
        
        try:
            while self.running:
                # Detect health
                health = self.engine.detect_system_health()
                
                # Update pulse if changed
                if health != self.engine.current_health:
                    print(f"\n[ION] Health change: {self.engine.current_health.value} → {health.value}")
                    print(f"      GPU Temp: {self.engine.gpu_temp:.1f}°C")
                    self.engine.update_pulse_params(health)
                    
                    # Log new params
                    print(f"[ECHO] New pulse speed: {self.engine.shader_uniforms['pulse_speed']*60:.1f} BPM")
                    print(f"[ECHO] Glow color: {self.engine.shader_uniforms['base_color']}")
                
                # Show current beat
                beat = self.engine.get_current_beat()
                if int(time.time()) % 5 == 0:  # Log every 5 seconds
                    print(f"   [{health.value}] Beat: {beat['beat_shape']:.2f}, "
                          f"Temp: {beat['gpu_temp']:.1f}°C", end="\r")
                
                time.sleep(0.1)  # Small sleep to prevent CPU hog
                
        except KeyboardInterrupt:
            print("\n\n[PULSE] Monitoring stopped")
            self.running = False
    
    def demo_pulse_states(self):
        """Demo all 3 pulse states sequentially"""
        print("\n🎵 Pulse-Sync Demo")
        print("=" * 60)
        
        states = [
            (SystemHealth.HEALTHY, "Normal system operation", 5),
            (SystemHealth.TIRED, "High load detected", 5),
            (SystemHealth.CRITICAL, "System under stress!", 5),
            (SystemHealth.HEALTHY, "Recovery", 3)
        ]
        
        for health, description, duration in states:
            print(f"\n[ION] State: {health.value}")
            print(f"      {description}")
            
            self.engine.update_pulse_params(health)
            beat_data = self.engine.get_current_beat()
            
            print(f"[ECHO] Pulse: {beat_data['pulse_speed']*60:.1f} BPM")
            print(f"[ECHO] Color: {beat_data['base_color']}")
            print(f"[ECHO] Shake: {beat_data['shake_amount']}")
            
            # Simulate beats
            start = time.time()
            while time.time() - start < duration:
                beat = self.engine.get_current_beat()
                bar = "█" * int(beat['beat_shape'] * 20) + "░" * (20 - int(beat['beat_shape'] * 20))
                print(f"   [{bar}] {beat['beat_shape']:.2f}", end="\r")
                time.sleep(0.05)
            print()
        
        print("\n✅ Demo complete")


def main():
    """Main demo and setup"""
    print("=" * 60)
    print("💓 Virabis Pulse-Sync System v1.0")
    print("   Echo (Shader Programmer + DJ)")
    print("   Ion (GPU Profiling + Kondisyon Antrenörü)")
    print("=" * 60)
    
    # Save shader files
    engine = PulseSyncEngine()
    engine.save_shader()
    
    # Run demo
    monitor = LogoPulseMonitor()
    monitor.demo_pulse_states()
    
    # Optional: Start continuous monitoring
    print("\n" + "-" * 60)
    print("Continuous monitoring mode (Ctrl+C to exit)")
    print("-" * 60)
    try:
        monitor.start_monitoring()
    except:
        pass


if __name__ == "__main__":
    main()
