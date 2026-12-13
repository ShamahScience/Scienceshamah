function sticker(k, cls = '') {
  const s = ['<path d="M50 8l12 26 28 3-21 19 6 28-25-14-25 14 6-28-21-19 28-3z" fill="#FFC93C" stroke="#D99A00" stroke-width="4"/>',
    '<path d="M50 86C18 64 8 46 14 30c6-16 28-18 36-2 8-16 30-14 36 2 6 16-4 34-36 56z" fill="#F2709C" stroke="#C9446F" stroke-width="4"/>',
    '<path d="M14 72L20 28l18 20 12-30 12 30 18-20 6 44z" fill="#FFC93C" stroke="#D99A00" stroke-width="4"/><circle cx="50" cy="16" r="6" fill="#E85A8B"/><rect x="14" y="72" width="72" height="10" rx="4" fill="#F2A900"/>',
    '<g fill="#F28CB8" stroke="#C9446F" stroke-width="3">' + [0, 72, 144, 216, 288].map(a => `<ellipse cx="50" cy="28" rx="14" ry="20" transform="rotate(${a} 50 50)"/>`).join('') + '</g><circle cx="50" cy="50" r="12" fill="#FFC93C"/>',
    '<path d="M34 6h12l8 30h-12zM66 6H54l-8 30h12z" fill="#3DA5E8"/><circle cx="50" cy="62" r="28" fill="#FFC93C" stroke="#D99A00" stroke-width="4"/><path d="M50 46l5 10 11 1-8 7 2 11-10-6-10 6 2-11-8-7 11-1z" fill="#fff"/>',
    ['#E5484D', '#F28C28', '#FFC93C', '#2FBF97', '#3DA5E8', '#8E5BD8'].map((c, i) => `<path d="M${8 + i * 6} 78a${42 - i * 6} ${42 - i * 6} 0 0 1 ${84 - i * 12} 0" fill="none" stroke="${c}" stroke-width="6"/>`).join(''),
    '<ellipse cx="32" cy="38" rx="22" ry="26" fill="#8E5BD8"/><ellipse cx="68" cy="38" rx="22" ry="26" fill="#8E5BD8"/><ellipse cx="34" cy="70" rx="15" ry="16" fill="#F2709C"/><ellipse cx="66" cy="70" rx="15" ry="16" fill="#F2709C"/><rect x="46" y="22" width="8" height="62" rx="4" fill="#3A2340"/>',
    '<path d="M62 10a40 40 0 1 0 28 62A32 32 0 1 1 62 10z" fill="#FFD966" stroke="#D99A00" stroke-width="4"/><circle cx="76" cy="26" r="4" fill="#FFC93C"/>',
    '<path d="M26 12h48v20c0 18-10 30-24 30S26 50 26 32z" fill="#FFC93C" stroke="#D99A00" stroke-width="4"/><path d="M26 18H12c0 14 8 20 16 20M74 18h14c0 14-8 20-16 20" fill="none" stroke="#D99A00" stroke-width="4"/><rect x="44" y="60" width="12" height="14" fill="#D99A00"/><rect x="30" y="74" width="40" height="12" rx="4" fill="#8E5BD8"/>'][k];
  return `<svg class="${cls}" viewBox="0 0 100 100" aria-hidden="true">${s}</svg>`;
}
function gift(c, i) {
  return `<svg class="gift" viewBox="0 0 140 130" aria-hidden="true"><rect x="16" y="54" width="108" height="70" rx="8" fill="${c}"/>
    <rect x="16" y="54" width="108" height="70" rx="8" fill="url(#dots${i})" opacity=".35"/><rect x="62" y="54" width="16" height="70" fill="#fff"/>
    <g class="lid"><rect x="8" y="36" width="124" height="24" rx="6" fill="${c}" stroke="#00000022" stroke-width="3"/><rect x="62" y="36" width="16" height="24" fill="#fff"/>
    <ellipse cx="52" cy="24" rx="18" ry="11" transform="rotate(-20 52 24)" fill="#fff" stroke="${c}" stroke-width="4"/><ellipse cx="88" cy="24" rx="18" ry="11" transform="rotate(20 88 24)" fill="#fff" stroke="${c}" stroke-width="4"/><circle cx="70" cy="34" r="9" fill="#fff" stroke="${c}" stroke-width="4"/></g>
    <defs><pattern id="dots${i}" width="14" height="14" patternUnits="userSpaceOnUse"><circle cx="4" cy="4" r="3" fill="#fff"/></pattern></defs>
    </svg>`;
}
const COL = ['#E85A8B', '#8E5BD8', '#3DA5E8', '#FFB020', '#2FBF97', '#F2709C', '#6C63FF', '#20A4B8', '#F28C28'];