// Hand-drawn arrows from numbers/labels outside the phone to the exact spot on the screen.
(function () {
  const NS = 'http://www.w3.org/2000/svg';
  const rnd = s => { const x = Math.sin(s * 999.7) * 43758.5453; return x - Math.floor(x); };

  function layout(stage, si) {
    const svg = stage.querySelector('.ink');
    const screen = stage.querySelector('.screen');
    const narrow = window.innerWidth <= 860;
    const wide = stage.closest('.m2') && !narrow;
    const S = stage.getBoundingClientRect(), R = screen.getBoundingClientRect();
    const px = R.left - S.left, py = R.top - S.top, pw = R.width, ph = R.height;
    const phone = stage.querySelector('.phone').getBoundingClientRect();
    const pl = phone.left - S.left, pr = phone.right - S.left;
    const tags = [...stage.querySelectorAll('.tag')];
    const items = tags.map((el, i) => {
      const x = +el.dataset.x, y = +el.dataset.y;
      const side = x < 50 ? 'left' : 'right';
      el.classList.toggle('left', side === 'left'); el.classList.toggle('right', side === 'right');
      const ly = el.dataset.ly != null ? py + ph * (+el.dataset.ly) / 100 : null;
      return { el, i, side, vin: el.dataset.in === 'v', ly, tx: px + pw * x / 100, ty: py + ph * y / 100 };
    });
    // place tags beside the phone (a little above or below the target so arrows swoop), never overlapping
    const gap = wide ? 74 : (narrow ? 10 : 34);
    for (const side of ['left', 'right']) {
      const list = items.filter(o => o.side === side).sort((a, b) => (a.ly ?? a.ty) - (b.ly ?? b.ty));
      let bottom = -Infinity;
      list.forEach((o, k) => {
        const w = o.el.offsetWidth, h = o.el.offsetHeight, nh = o.el.querySelector('.num').offsetHeight;
        const swing = narrow ? 0 : (k % 2 ? 26 : -26);
        let top = (o.ly ?? o.ty + swing) - nh / 2;
        top = Math.max(top, bottom + (wide ? 22 : 10), 0);
        o.top = top; o.h = h;
        o.el.style.left = (side === 'left' ? pl - gap - w : pr + gap) + 'px';
        bottom = top + h;
      });
      // if the last ones ran past the bottom, push the stack back up without overlaps
      let limit = S.height;
      for (let k = list.length - 1; k >= 0; k--) {
        const o = list[k];
        o.top = Math.min(o.top, limit - o.h);
        limit = o.top - (wide ? 22 : 10);
      }
      list.forEach(o => { o.el.style.top = o.top + 'px'; });
    }
    const ptop = phone.top - S.top;
    svg.innerHTML = '';
    for (const o of items) {
      const n = o.el.querySelector('.num').getBoundingClientRect();
      const cx = n.left - S.left + n.width / 2, cy = n.top - S.top + n.height / 2;
      const seed = si * 17 + o.i * 5 + 1;
      const ex = o.tx, ey = o.ty;
      // entry point just outside the phone; from there a short straight stroke to the target
      let ix, iy, hx, hy;
      if (o.vin) { ix = ex; iy = ptop - 8; hx = 0; hy = 1; }
      else if (o.side === 'left') { ix = pl - 8; iy = ey; hx = 1; hy = 0; }
      else { ix = pr + 8; iy = ey; hx = -1; hy = 0; }
      // start on the number's edge, heading toward the phone
      let sdx = ix - cx, sdy = iy - cy; const sl = Math.hypot(sdx, sdy) || 1;
      const sx = cx + sdx / sl * (n.width / 2 + 5), sy = cy + sdy / sl * (n.height / 2 + 5);
      // curve: leave the number sideways, arrive at the entry point already pointing at the target
      const reach = Math.max(28, Math.hypot(ix - sx, iy - sy) * 0.55);
      const c1x = o.vin ? sx - (sx - ix) * 0.5 : sx + hx * reach, c1y = o.vin ? sy : sy;
      const c2x = ix - hx * reach, c2y = iy - hy * reach;
      const pts = [];
      for (let k = 0; k <= 22; k++) {
        const t = k / 22, u = 1 - t;
        let x = u*u*u*sx + 3*u*u*t*c1x + 3*u*t*t*c2x + t*t*t*ix;
        let y = u*u*u*sy + 3*u*u*t*c1y + 3*u*t*t*c2y + t*t*t*iy;
        const w = Math.sin(t * Math.PI) * 2 * (rnd(seed + k) - 0.5);
        x += w; y += w * 0.6; pts.push([x, y]);
      }
      pts.push([ex - hx * 2, ey - hy * 2]);
      let d = `M${pts[0][0].toFixed(1)},${pts[0][1].toFixed(1)}`;
      for (let k = 1; k < pts.length - 2; k++) {
        const [x1, y1] = pts[k], [x2, y2] = pts[k + 1];
        d += ` Q${x1.toFixed(1)},${y1.toFixed(1)} ${((x1 + x2) / 2).toFixed(1)},${((y1 + y2) / 2).toFixed(1)}`;
      }
      d += ` L${ix.toFixed(1)},${iy.toFixed(1)} L${(ex - hx * 2).toFixed(1)},${(ey - hy * 2).toFixed(1)}`;
      const tx = ex - hx * 2, ty = ey - hy * 2;
      const H = 14, A = 0.5 + rnd(seed + 40) * 0.12;
      const l = [tx - H * (hx * Math.cos(A) - hy * Math.sin(A)), ty - H * (hy * Math.cos(A) + hx * Math.sin(A))];
      const r = [tx - H * (hx * Math.cos(-A) - hy * Math.sin(-A)), ty - H * (hy * Math.cos(-A) + hx * Math.sin(-A))];
      const g = document.createElementNS(NS, 'g');
      g.style.setProperty('--bx', (-hx * 6).toFixed(1) + 'px'); g.style.setProperty('--by', (-hy * 6).toFixed(1) + 'px');
      const body = document.createElementNS(NS, 'path'); body.setAttribute('class', 'body'); body.setAttribute('d', d);
      const head = document.createElementNS(NS, 'path'); head.setAttribute('class', 'head');
      head.setAttribute('d', `M${l[0].toFixed(1)},${l[1].toFixed(1)} L${tx.toFixed(1)},${ty.toFixed(1)} L${r[0].toFixed(1)},${r[1].toFixed(1)}`);
      const hb = body.cloneNode(), hh = head.cloneNode();
      hb.setAttribute('class', 'halo'); hh.setAttribute('class', 'halo h');
      g.append(hb, hh, body, head); svg.append(g);
      const L = body.getTotalLength();
      for (const el of [body, hb]) { el.style.strokeDasharray = L; el.style.strokeDashoffset = stage.dataset.shown ? 0 : L; el.style.animationDelay = (o.i * 0.35) + 's'; }
      for (const el of [head, hh]) { el.style.opacity = stage.dataset.shown ? 1 : 0; el.style.animationDelay = (o.i * 0.35 + 0.8) + 's'; }
      hb.classList.add('body'); hh.classList.add('head');
      if (stage.dataset.shown) g.classList.add('live');
      g.style.animationDelay = (o.i * 0.35) + 's';
    }
  }

  function show(stage) {
    if (stage.dataset.shown) return;
    stage.dataset.shown = '1';
    stage.querySelectorAll('.ink g').forEach((g, i) => {
      g.classList.add('on');
      setTimeout(() => g.classList.add('live'), 1200 + i * 350);
    });
  }

  function all() { document.querySelectorAll('.stage').forEach(layout); }
  window.addEventListener('load', () => {
    all();
    const io = 'IntersectionObserver' in window ? new IntersectionObserver(es => es.forEach(e => e.isIntersecting && show(e.target)), { threshold: 0.35 }) : null;
    document.querySelectorAll('.stage').forEach(s => io ? io.observe(s) : show(s));
  });
  let t; window.addEventListener('resize', () => { clearTimeout(t); t = setTimeout(all, 120); });
  if (document.fonts) document.fonts.ready.then(all);
})();
