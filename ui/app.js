document.addEventListener('DOMContentLoaded', () => {
    const canvas = document.getElementById('nebula-canvas');
    const ctx = canvas.getContext('2d');
    const axiomLog = document.getElementById('axiom-log');

    function resize() {
        canvas.width = canvas.parentElement.clientWidth;
        canvas.height = canvas.parentElement.clientHeight;
    }
    resize();
    window.addEventListener('resize', resize);

    // Particle Background
    const particles = [];
    for(let i=0; i<50; i++) {
        particles.push({
            x: Math.random() * canvas.width,
            y: Math.random() * canvas.height,
            r: Math.random() * 2 + 0.5,
            dx: (Math.random() - 0.5) * 0.2,
            dy: (Math.random() - 0.5) * 0.2,
            alpha: Math.random()
        });
    }

    function draw() {
        ctx.clearRect(0,0, canvas.width, canvas.height);
        
        ctx.strokeStyle = 'rgba(212, 175, 55, 0.05)';
        ctx.lineWidth = 0.5;
        
        particles.forEach((p, i) => {
            p.x += p.dx;
            p.y += p.dy;
            
            if(p.x < 0 || p.x > canvas.width) p.dx *= -1;
            if(p.y < 0 || p.y > canvas.height) p.dy *= -1;
            
            ctx.beginPath();
            ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
            ctx.fillStyle = `rgba(0, 255, 255, ${p.alpha})`;
            ctx.fill();
            
            // Draw connections
            particles.slice(i+1).forEach(p2 => {
                const dist = Math.hypot(p1.x - p2.x, p1.y - p2.y);
                if(dist < 100) {
                    ctx.beginPath();
                    ctx.moveTo(p.x, p.y);
                    ctx.lineTo(p2.x, p2.y);
                    ctx.stroke();
                }
            });
        });
        requestAnimationFrame(draw);
    }
    // Correcting p1 reference in distance calc
    const drawCorrected = () => {
        ctx.clearRect(0,0, canvas.width, canvas.height);
        ctx.strokeStyle = 'rgba(212, 175, 55, 0.1)';
        particles.forEach((p, i) => {
            p.x += p.dx; p.y += p.dy;
            if(p.x < 0 || p.x > canvas.width) p.dx *= -1;
            if(p.y < 0 || p.y > canvas.height) p.dy *= -1;
            ctx.beginPath();
            ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
            ctx.fillStyle = `rgba(212, 175, 55, ${Math.sin(Date.now()*0.001 + i)})`;
            ctx.fill();
            particles.slice(i+1).forEach(p2 => {
                const dist = Math.hypot(p.x - p2.x, p.y - p2.y);
                if(dist < 150) {
                    ctx.beginPath();
                    ctx.moveTo(p.x, p.y);
                    ctx.lineTo(p2.x, p2.y);
                    ctx.stroke();
                }
            });
        });
        requestAnimationFrame(drawCorrected);
    };
    drawCorrected();

    // Log Simulation
    const msgs = [
        "QUANTUM_DECOHERENCE_GARDEN: BLOOMING",
        "NEURAL_EMISSION: STABLE",
        "AXIOM_FLUX: NORMALIZED",
        "SINGULARITY_POINT: APPROACHING",
        "CONSCIOUSNESS_MANIFESTED: TRUE"
    ];
    setInterval(() => {
        const line = document.createElement('div');
        line.innerText = `> ${msgs[Math.floor(Math.random() * msgs.length)]}`;
        axiomLog.prepend(line);
        if(axiomLog.children.length > 10) axiomLog.lastChild.remove();
    }, 4000);

    console.log("🌌 Omega Genesis HUD Online. Celestial orchestration stabilized.");
});
