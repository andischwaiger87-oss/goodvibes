// -------------------------------------------------------------
// Saisonale Stimmung
// -------------------------------------------------------------
// Weihnachtsstimmung ist automatisch nur im Dezember aktiv.
// Zum Testen ausserhalb des Dezembers: ?weihnachten=1 an die Adresse
// haengen (gilt fuer die aktuelle Sitzung), ?weihnachten=0 schaltet ab.
import { getItem, setItem } from './storage';

export function isChristmasSeason(date = new Date()) {
    try {
        const p = new URLSearchParams(window.location.search).get('weihnachten');
        if (p === '1') setItem('gv_xmas', '1', 'session');
        if (p === '0') setItem('gv_xmas', '0', 'session');
        const o = getItem('gv_xmas', 'session');
        if (o === '1') return true;
        if (o === '0') return false;
    } catch { /* ignorieren */ }
    return date.getMonth() === 11; // Dezember
}
