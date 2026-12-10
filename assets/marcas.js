/* GeoIAN · Registro de marcas Cencosud y carga de logos oficiales.
   Los logos NO se incluyen en el repositorio: son marcas registradas de sus titulares.
   Para mostrarlos, copie los archivos oficiales autorizados en assets/logos/ con estos nombres:
   cencosud.svg, jumbo.svg, santaisabel.svg, spid.svg, paris.svg, easy.svg, mall.svg (también .png o .webp).
   Si un archivo no existe, se muestra el nombre de la marca en su color.
   Autor: Ian Arias Carrasco (GeoIAN) · Licencia MIT (solo el código) */
(function () {
  'use strict';
  const MARCAS = {
    cencosud:    { n: 'Cencosud',     c: '#1f5fa8', t: '#ffffff', f: 'Holding retail' },
    jumbo:       { n: 'Jumbo',        c: '#3fbf5f', t: '#ffffff', f: 'Hipermercado' },
    santaisabel: { n: 'Santa Isabel', c: '#ff4d5e', t: '#ffffff', f: 'Supermercado' },
    spid:        { n: 'Spid',         c: '#ff6ad5', t: '#ffffff', f: 'Compra rápida' },
    paris:       { n: 'Paris',        c: '#b98cff', t: '#ffffff', f: 'Tienda por departamento' },
    easy:        { n: 'Easy',         c: '#ff9f43', t: '#1d2a3a', f: 'Mejoramiento del hogar' },
    mall:        { n: 'Cenco Malls',  c: '#12b3ef', t: '#ffffff', f: 'Centro comercial' },
    puntos:      { n: 'Puntos Cencosud', c: '#b57fff', t: '#ffffff', f: 'Programa de fidelización' }
  };
  const BASE = (document.currentScript && document.currentScript.src.replace(/marcas\.js.*$/, '')) || 'assets/';
  const LOGO = {};
  const EXT = ['png', 'svg', 'webp'];
  const REDONDO = { cencosud: false };
  function probar(url) {
    return new Promise(res => { const i = new Image(); i.onload = () => res(i.naturalWidth > 0 ? url : null); i.onerror = () => res(null); i.src = url; });
  }
  async function cargarLogos() {
    await Promise.all(Object.keys(MARCAS).map(async id => {
      for (const e of EXT) { const u = await probar(`${BASE}logos/${id}.${e}`); if (u) { LOGO[id] = u; return; } }
      LOGO[id] = null;
    }));
    document.querySelectorAll('[data-marca]').forEach(el => pintar(el));
    document.dispatchEvent(new CustomEvent('logos-listos', { detail: LOGO }));
    return LOGO;
  }
  function esc(s) { return String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c])); }
  /* HTML de un distintivo de marca: logo si existe, o nombre con su color. */
  function chip(id, alto) {
    const m = MARCAS[id] || { n: id, c: '#4aa3e8', t: '#fff' }, h = alto || 22;
    if (LOGO[id]) return (id === 'cencosud' || id === 'mall')
      ? `<img class="mk-logo" src="${LOGO[id]}" alt="${esc(m.n)}" title="${esc(m.n)}" style="height:${h}px;width:auto;vertical-align:middle;background:#fff;border-radius:${Math.round(h / 3)}px;padding:${Math.round(h * .18)}px ${Math.round(h * .35)}px">`
      : `<img class="mk-logo" src="${LOGO[id]}" alt="${esc(m.n)}" title="${esc(m.n)}" style="height:${Math.round(h * 1.5)}px;width:auto;vertical-align:middle">`;
    return `<span class="mk-txt" style="display:inline-block;background:${m.c};color:${m.t};font-weight:800;font-size:${Math.round(h * .55)}px;line-height:${h}px;padding:0 ${Math.round(h * .4)}px;border-radius:${Math.round(h / 3)}px;letter-spacing:.02em;white-space:nowrap;vertical-align:middle">${esc(m.n)}</span>`;
  }
  function pintar(el) { el.innerHTML = chip(el.dataset.marca, +el.dataset.alto || 22); }
  window.GeoMarcas = { MARCAS, LOGO, cargarLogos, chip, pintar };
})();
