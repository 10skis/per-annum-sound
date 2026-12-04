// Scene gallery (v0.171): copy to web/_gallery.js, load it in the page, then galleryShow([...ids], "band" | "margins").
// Draws each station's scene in a strip over the page at 640 x 420, so scenes can be compared at 1:1. Delete the copy before committing
window.galleryShow = (ids, mode, t0 = 12.3) => {
  let c = document.getElementById("gal"); if (!c) { c = document.createElement("canvas"); c.id = "gal"; Object.assign(c.style, { position: "fixed", left: 0, top: 0, zIndex: 99999 }); document.body.appendChild(c); }
  const W = 640, H = 420, dpr = devicePixelRatio || 1; c.width = W * dpr; c.height = H * dpr; c.style.width = W + "px"; c.style.height = H + "px";
  const g = c.getContext("2d"); g.setTransform(dpr, 0, 0, dpr, 0, 0); g.fillStyle = "#0b0d10"; g.fillRect(0, 0, W, H);
  const rowH = H / ids.length;
  ids.forEach((id, i) => {
    const th = SPECIAL_THEMES[id]; g.save(); g.translate(0, i * rowH); g.beginPath(); g.rect(0, 0, W, rowH); g.clip();
    const bh = rowH - 14; g.translate(0, 14); const st = (STATION[id] && STATION[id].st) || {};
    const e = mode === "band" ? { g, W, H: bh, now: t0 + i, dt: .03, still: false, u: { left: W / 2, right: W / 2, top: -99 }, st, desktop: true, band: true, bass: .6, kick: .5, outside: () => true, mx: -1, my: -1 }
      : { g, W, H: bh, now: t0 + i, dt: .03, still: false, u: { left: 200, right: 440, top: 20, bottom: bh }, st, desktop: true, bass: .6, kick: .5, ink: "#a07020", hot: "#ffb000", outside: (x, y) => x < 200 || x > 440, boxes: [] };
    try { (mode === "band" ? (th.band || th.draw) : th.draw).call(th, e, {}); } catch (err) { g.fillStyle = "red"; g.fillText(String(err).slice(0, 90), 10, 30); }
    g.restore(); g.globalAlpha = 1; g.shadowBlur = 0; g.fillStyle = "#888"; g.font = "11px monospace"; g.fillText(id, 4, i * rowH + 11);
  });
};
