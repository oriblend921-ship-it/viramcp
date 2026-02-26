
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
float getBeat(float time, float speed) {
    float period = 1.0 / speed;
    float phase = mod(time, period) / period;
    
    // Heartbeat shape
    if (phase < 0.3) return phase / 0.3;
    else if (phase < 0.5) return 1.0;
    else return max(0.0, 1.0 - (phase - 0.5) / 0.5);
}

// Glow effect
vec3 applyGlow(vec3 color, float intensity, float beat) {
    vec3 glow = color * intensity * beat;
    return color + glow * 0.5;
}

// Shake effect for critical state
vec2 applyShake(vec2 uv, float amount, float time) {
    float shake_x = sin(time * 50.0) * amount;
    float shake_y = cos(time * 43.0) * amount;
    return uv + vec2(shake_x, shake_y);
}

void main() {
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
}
