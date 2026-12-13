/* OFERTAS DE LA WEB
   Para añadir una oferta, copia un bloque { ... } y cambia los datos:
     house: 'mali' o 'dudi'
     from:  primera noche con descuento (AAAA-MM-DD)
     to:    día de salida en que acaba (esa noche ya NO tiene descuento)
     pct:   porcentaje de descuento
     title: el nombre que se ve en la web (inglés / español / alemán)
   Cuando pasa la fecha "to", la oferta desaparece sola de la web.
   Solo se marcan las noches libres: las ocupadas no salen como oferta. */
window.OFFERS = [
  { house: 'mali', from: '2027-01-01', to: '2027-02-01', pct: 15,
    title: { en: 'January offer', es: 'Oferta de enero', de: 'Januar-Angebot' } },
];
