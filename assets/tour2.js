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
      return { el, i, side, tx: px + pw * x / 100, ty: py + ph * y / 100 };
    });
    // place tags beside the phone, then push apart so they never overlap
    const gap = wide ? 70 : (narrow ? 12 : 34);
    for (const side of ['left', 'right']) {
      const list = items.filter(o => o.side === side).sort((a, b) => a.ty - b.ty);
      let bottom = -Infinity;
      for (const o of list) {
        const w = o.el.offsetWidth, h = o.el.offsetHeight, nh = o.el.querySelector('.num').offsetHeight;
        let top = o.ty - nh / 2 - (wide ? 6 : 0);
        top = Math.max(top, bottom + (wide ? 22 : 12));
        top = Math.min(Math.max(top, -10), S.height - h + 10);
        o.el.style.top = top + 'px';
        o.el.style.left = (side === 'left' ? pl - gap - w : pr + gap) + 'px';
        bottom = top + h;
      }
    }
    // draw
    svg.innerHTML = '';
    for (const o of items) {
      const n = o.el.querySelector('.num').getBoundingClientRect();
      const cx = n.left - S.left + n.width / 2, cy = n.top - S.top + n.height / 2;
      let dx = o.tx - cx, dy = o.ty - cy; const len = Math.hypot(dx, dy) || 1;
      const ux = dx / len, uy = dy / len;
      const sx = cx + ux * (n.width / 2 + 5), sy = cy + uy * (n.height / 2 + 5);
      const ex = o.tx - ux * 3, ey = o.ty - uy * 3;
      const seed = si * 17 + o.i * 5 + 1;
      const bend = (o.i % 2 ? 1 : -1) * Math.min(60, len * 0.22) * (0.7 + rnd(seed) * 0.5);
      const mx = (sx + ex) / 2 - uy * bend, my = (sy + ey) / 2 + ux * bend;
      // sample the curve with a little wobble, like a pen
      const pts = [];
      for (let k = 0; k <= 18; k++) {
        const t = k / 18, a = (1 - t) * (1 - t), b = 2 * (1 - t) * t, c = t * t;
        let x = a * sx + b * mx + c * ex, y = a * sy + b * my + c * ey;
        const w = Math.sin(t * Math.PI) * 1.6 * (rnd(seed + k) - 0.5);
        x += -uy * w; y += ux * w; pts.push([x, y]);
      }
      let d = `M${pts[0][0].toFixed(1)},${pts[0][1].toFixed(1)}`;
      for (let k = 1; k < pts.length - 1; k++) {
        const [x1, y1] = pts[k], [x2, y2] = pts[k + 1];
        d += ` Q${x1.toFixed(1)},${y1.toFixed(1)} ${((x1 + x2) / 2).toFixed(1)},${((y1 + y2) / 2).toFixed(1)}`;
      }
      d += ` L${ex.toFixed(1)},${ey.toFixed(1)}`;
      // arrow head follows the end of the curve
      let hx = ex - mx, hy = ey - my; const hl = Math.hypot(hx, hy) || 1; hx /= hl; hy /= hl;
      const H = 15, A = 0.5 + rnd(seed + 40) * 0.12;
      const l = [ex - H * (hx * Math.cos(A) - hy * Math.sin(A)), ey - H * (hy * Math.cos(A) + hx * Math.sin(A))];
      const r = [ex - H * (hx * Math.cos(-A) - hy * Math.sin(-A)), ey - H * (hy * Math.cos(-A) + hx * Math.sin(-A))];
      const g = document.createElementNS(NS, 'g');
      g.style.setProperty('--bx', (-hx * 7).toFixed(1) + 'px'); g.style.setProperty('--by', (-hy * 7).toFixed(1) + 'px');
      const body = document.createElementNS(NS, 'path'); body.setAttribute('class', 'body'); body.setAttribute('d', d);
      const head = document.createElementNS(NS, 'path'); head.setAttribute('class', 'head');
      head.setAttribute('d', `M${l[0].toFixed(1)},${l[1].toFixed(1)} L${ex.toFixed(1)},${ey.toFixed(1)} L${r[0].toFixed(1)},${r[1].toFixed(1)}`);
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
