// NexusAI Original Stable Interaction Layer



const decryptText = (element, finalText, duration = 1000) => {
    if (!element) return;
    const chars = '01▲▼_x+*[]{}<>/\\$&#%@ABCDEFGHIJKLMNOPQRSTUVWXYZ';
    let segments = [];
    let tempText = finalText;
    let match;
    let regex = /(<[^>]+>|[^<]+)/g;
    while ((match = regex.exec(tempText)) !== null) {
        segments.push({
            text: match[0],
            isTag: match[0].startsWith('<')
        });
    }
    
    let progress = 0;
    const intervalTime = 30;
    const steps = duration / intervalTime;
    
    const interval = setInterval(() => {
        progress += 1;
        const percent = progress / steps;
        let output = '';
        
        segments.forEach(seg => {
            if (seg.isTag) {
                output += seg.text;
            } else {
                const segLen = seg.text.length;
                for (let i = 0; i < segLen; i++) {
                    if (seg.text[i] === ' ' || seg.text[i] === '\n') {
                        output += seg.text[i];
                    } else if (i / segLen < percent) {
                        output += seg.text[i];
                    } else {
                        output += chars[Math.floor(Math.random() * chars.length)];
                    }
                }
            }
        });
        
        element.innerHTML = output;
        
        if (progress >= steps) {
            clearInterval(interval);
            element.innerHTML = finalText;
        }
    }, intervalTime);
};

// Expose utilities globally
window.decryptText = decryptText;

document.addEventListener('DOMContentLoaded', () => {
    // ── MOUSE GLOW ──
    const glow = document.createElement('div');
    glow.className = 'mouse-glow';
    document.body.appendChild(glow);

    document.addEventListener('mousemove', (e) => {
        glow.style.left = e.clientX + 'px';
        glow.style.top = e.clientY + 'px';
    });

    // ── DOCK MAGNIFICATION ──
    const dock = document.getElementById('mac-dock');
    if (dock) {
        const items = dock.querySelectorAll('.dock-item');
        dock.addEventListener('mousemove', (e) => {
            items.forEach(item => {
                const rect = item.getBoundingClientRect();
                const x = e.clientX - (rect.left + rect.width / 2);
                const distance = Math.abs(x);
                const scale = 1 + Math.max(0, 1 - distance / 150) * 0.25;
                item.style.transform = `scale(${scale})`;
                item.style.zIndex = Math.round(scale * 10);
            });
        });
        dock.addEventListener('mouseleave', () => {
            items.forEach(item => {
                item.style.transform = `scale(1)`;
                item.style.zIndex = 1;
            });
        });
    }

    // ── INTERACTIVE NEURAL PARTICLE GRID ──
    const canvas = document.getElementById('bg-canvas');
    if (canvas) {
        const ctx = canvas.getContext('2d');
        let w, h;
        const maxParticles = 5000;
        const particles = [];
        let mouse = { x: null, y: null };

        const init = () => {
            w = canvas.width = window.innerWidth;
            h = canvas.height = window.innerHeight;
            populate();
        };

        class Particle {
            constructor() {
                this.reset();
                this.y = Math.random() * h;
            }

            reset() {
                this.x = Math.random() * w;
                this.y = h + Math.random() * 100;
                this.z = Math.random() * 1.35 + 0.15; // 3D Depth parallax scaling (Z-depth)
                this.size = (Math.random() * 1.5 + 0.6) * this.z;
                this.speedY = (Math.random() * 0.35 + 0.08) * this.z; // Closer particles drift faster
                this.speedX = (Math.random() * 0.16 - 0.08) * this.z;
                this.opacity = (Math.random() * 0.35 + 0.05) * this.z; // Closer particles are brighter
                this.frequency = Math.random() * 0.01 + 0.005;
                this.angle = Math.random() * Math.PI;
            }

            update() {
                this.y -= this.speedY;
                this.angle += this.frequency;
                this.x += Math.sin(this.angle) * 0.12 + this.speedX;

                // Mouse Repulsion (Only significantly affects mid-to-front layer particles for realistic depth physics)
                if (mouse.x !== null && mouse.y !== null && this.z > 0.4) {
                    const dx = this.x - mouse.x;
                    const dy = this.y - mouse.y;
                    const dist = Math.sqrt(dx * dx + dy * dy);
                    if (dist < 150) {
                        const force = (150 - dist) / 150;
                        const angle = Math.atan2(dy, dx);
                        this.x += Math.cos(angle) * force * 1.8 * this.z;
                        this.y += Math.sin(angle) * force * 1.8 * this.z;
                    }
                }

                if (this.y < -10 || this.x < -10 || this.x > w + 10) {
                    this.reset();
                }
            }

            draw() {
                ctx.fillStyle = `rgba(0, 229, 255, ${this.opacity})`;
                if (this.size < 1.1) {
                    ctx.fillRect(this.x - this.size / 2, this.y - this.size / 2, this.size, this.size);
                } else {
                    ctx.beginPath();
                    ctx.arc(this.x, this.y, this.size, 0, Math.PI * 2);
                    ctx.fill();
                }

                // Faint cosmic glow ring for closer foreground particles
                if (this.size > 2 && this.z > 0.9) {
                    ctx.fillStyle = `rgba(0, 229, 255, ${this.opacity * 0.25})`;
                    ctx.beginPath();
                    ctx.arc(this.x, this.y, this.size * 2.5, 0, Math.PI * 2);
                    ctx.fill();
                }
            }
        }

        const populate = () => {
            particles.length = 0;
            for (let i = 0; i < maxParticles; i++) {
                particles.push(new Particle());
            }
            // Sort particles by depth Z so larger particles are drawn on top of smaller ones (realistic depth ordering!)
            particles.sort((a, b) => a.z - b.z);
        };

        const draw = () => {
            ctx.clearRect(0, 0, w, h);

            // Draw HUD Scanline Grid
            ctx.strokeStyle = 'rgba(0, 229, 255, 0.025)';
            ctx.lineWidth = 1;
            for (let i = 0; i < w; i += 50) {
                ctx.beginPath();
                ctx.moveTo(i, 0);
                ctx.lineTo(i, h);
                ctx.stroke();
            }
            for (let j = 0; j < h; j += 50) {
                ctx.beginPath();
                ctx.moveTo(0, j);
                ctx.lineTo(w, j);
                ctx.stroke();
            }

            // Draw Connection Synapses (Run loop on a subset of the closest particles to safeguard stellar 60fps performance)
            const synapseLimit = Math.min(particles.length, 120);
            for (let a = 0; a < synapseLimit; a++) {
                for (let b = a + 1; b < synapseLimit; b++) {
                    const dx = particles[a].x - particles[b].x;
                    const dy = particles[a].y - particles[b].y;
                    const dist = Math.sqrt(dx * dx + dy * dy);
                    if (dist < 65) {
                        const alpha = (1 - (dist / 65)) * 0.035 * Math.min(particles[a].z, particles[b].z);
                        ctx.strokeStyle = `rgba(0, 229, 255, ${alpha})`;
                        ctx.lineWidth = 0.4 * Math.min(particles[a].z, particles[b].z);
                        ctx.beginPath();
                        ctx.moveTo(particles[a].x, particles[a].y);
                        ctx.lineTo(particles[b].x, particles[b].y);
                        ctx.stroke();
                    }
                }
            }

            // Update & Draw Particles
            particles.forEach(p => {
                p.update();
                p.draw();
            });

            requestAnimationFrame(draw);
        };

        window.addEventListener('mousemove', (e) => {
            mouse.x = e.clientX;
            mouse.y = e.clientY;
        });

        window.addEventListener('mouseleave', () => {
            mouse.x = null;
            mouse.y = null;
        });

        window.addEventListener('resize', init);
        init();
        draw();
    }

    // ── INITIALIZE MAGNETIC BUTTON INTERACTIONS ──
    const initMagneticButtons = () => {
        const buttons = document.querySelectorAll('.magnetic-btn');
        buttons.forEach(btn => {
            btn.addEventListener('mousemove', (e) => {
                const rect = btn.getBoundingClientRect();
                const x = e.clientX - rect.left - (rect.width / 2);
                const y = e.clientY - rect.top - (rect.height / 2);
                btn.style.transform = `translate(${x * 0.28}px, ${y * 0.28}px)`;
                btn.style.boxShadow = '0 0 20px rgba(0, 229, 255, 0.45)';
            });
            btn.addEventListener('mouseleave', () => {
                btn.style.transform = 'translate(0px, 0px)';
                btn.style.boxShadow = '';
            });
        });
    };
    window.initMagneticButtons = initMagneticButtons;
    initMagneticButtons();

    // ── DECRYPT HERO TITLE ON PAGE LOAD ──
    const heroTitleSpan = document.querySelector('.hero-title span');
    if (heroTitleSpan) {
        const originalText = heroTitleSpan.innerHTML;
        decryptText(heroTitleSpan, originalText, 1200);
    }
});

function showToast(msg) {
    const t = document.getElementById('toast');
    if (!t) return;
    t.textContent = msg;
    t.style.display = 'block';
    setTimeout(() => t.style.display = 'none', 3000);
}
