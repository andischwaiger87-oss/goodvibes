import React, { useEffect, useRef } from 'react';

/**
 * Leichter Schneefall (Canvas, sehr sparsam).
 * - wenige, sanfte Flocken in zarten Blautönen (auf hellem Grund sichtbar)
 * - pausiert, wenn der Tab nicht sichtbar ist
 * - aus bei "Bewegung reduzieren"
 */
export default function Snowfall() {
    const ref = useRef(null);

    useEffect(() => {
        if (window.matchMedia?.('(prefers-reduced-motion: reduce)').matches) return;
        const canvas = ref.current;
        const ctx = canvas.getContext('2d');
        let w = 0, h = 0, raf = 0, flakes = [];
        const dpr = Math.min(window.devicePixelRatio || 1, 2);
        const COLORS = ['199,210,254', '191,219,254', '221,214,254', '255,255,255'];

        const make = (initial) => ({
            x: Math.random() * w,
            y: initial ? Math.random() * h : -10,
            r: 1.2 + Math.random() * 2.6,
            vy: 0.25 + Math.random() * 0.65,
            sway: 0.4 + Math.random() * 0.9,
            phase: Math.random() * Math.PI * 2,
            a: 0.45 + Math.random() * 0.45,
            c: COLORS[Math.floor(Math.random() * COLORS.length)],
        });

        const resize = () => {
            w = window.innerWidth; h = window.innerHeight;
            canvas.width = w * dpr; canvas.height = h * dpr;
            canvas.style.width = w + 'px'; canvas.style.height = h + 'px';
            ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
            const target = Math.min(80, Math.round((w * h) / 16000));
            while (flakes.length < target) flakes.push(make(true));
            flakes.length = target;
        };

        const tick = (t) => {
            ctx.clearRect(0, 0, w, h);
            for (const f of flakes) {
                f.y += f.vy;
                f.x += Math.sin(t / 1600 + f.phase) * f.sway * 0.35;
                if (f.y > h + 10) Object.assign(f, make(false));
                ctx.beginPath();
                ctx.arc(f.x, f.y, f.r, 0, Math.PI * 2);
                ctx.fillStyle = `rgba(${f.c},${f.a})`;
                ctx.shadowColor = 'rgba(99,102,241,0.25)';
                ctx.shadowBlur = f.c === '255,255,255' ? 4 : 0;
                ctx.fill();
            }
            raf = requestAnimationFrame(tick);
        };

        const onVis = () => {
            cancelAnimationFrame(raf);
            if (!document.hidden) raf = requestAnimationFrame(tick);
        };

        resize();
        raf = requestAnimationFrame(tick);
        window.addEventListener('resize', resize);
        document.addEventListener('visibilitychange', onVis);
        return () => {
            cancelAnimationFrame(raf);
            window.removeEventListener('resize', resize);
            document.removeEventListener('visibilitychange', onVis);
        };
    }, []);

    return <canvas ref={ref} aria-hidden="true" className="pointer-events-none fixed inset-0 z-30" />;
}
