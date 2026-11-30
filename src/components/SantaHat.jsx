import React from 'react';

/** Kleine Weihnachtsmütze (eigene Zeichnung) für die Tiere. */
export default function SantaHat({ className = '' }) {
    return (
        <svg viewBox="0 0 100 80" aria-hidden="true" className={className}>
            <path d="M12 58 C16 26 42 6 68 9 C83 11 92 21 95 31 C86 29 79 31 75 37 C80 43 84 51 88 58 Z" fill="#e11d48" />
            <path d="M30 52 C34 30 50 16 66 14" stroke="#fb7185" strokeWidth="4" strokeLinecap="round" fill="none" opacity=".55" />
            <rect x="4" y="52" width="92" height="20" rx="10" fill="#fff" stroke="#e2e8f0" strokeWidth="1.5" />
            <circle cx="95" cy="31" r="9" fill="#fff" stroke="#e2e8f0" strokeWidth="1.5" />
        </svg>
    );
}
