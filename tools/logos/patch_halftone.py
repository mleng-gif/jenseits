import sys
p = sys.argv[1]; s = open(p).read()
if 'fieldm' not in s:
    a = '"field":{"editor":"text","default":""},'
    assert s.count(a) == 1; s = s.replace(a, a + '"fieldm":{"editor":"text","default":""},')
    a = "prev.field !== this.props.field)"
    assert s.count(a) == 1; s = s.replace(a, "prev.field !== this.props.field || prev.fieldm !== this.props.fieldm)")
    a = "const src = this.props.field || '/_blob/40cd087330a76e390cdae2fc401c3bd4';"
    assert s.count(a) == 1
    s = s.replace(a, "const src = (this.props.fieldm && this.w < 2880 * this.s * 0.8) ? this.props.fieldm : (this.props.field || '/_blob/40cd087330a76e390cdae2fc401c3bd4');")
    open(p, 'w').write(s)

# ---- twin orbit text under the flow field (orbit="twin") ----
s = open(p).read()
if 'orbitRing' not in s:
    a = '"vx":{"editor":"float","default":null},'
    assert s.count(a) == 1; s = s.replace(a, '"orbit":{"editor":"enum","options":["","twin"],"default":""},' + a)
    a = "  lumFlow(x, y, t) {"
    assert s.count(a) == 1
    s = s.replace(a, r'''  orbitRing(g, mw, mh, text, rx, tilt, phase, dir, gain) {
    const SQ = 0.8;
    g.font = "800 100px 'Inter Tight', 'Helvetica Neue', Arial, sans-serif";
    const chars = [...text], adv = chars.map(c => g.measureText(c).width * SQ);
    const total = adv.reduce((a, b) => a + b, 0), size = (rx * 2 * Math.PI) / total * 100;
    const cx = mw / 2 + this.px * 30, cy = mh * 0.44 + this.py * 24, f = rx * 4.6;
    const tl = tilt + this.py * 0.35, yaw = this.px * 0.25, pts = [];
    let acc = 0;
    for (let i = 0; i < adv.length; i++) {
      const a = phase * dir + (acc + adv[i] / 2) / total * Math.PI * 2; acc += adv[i];
      const X = rx * Math.cos(a + yaw), Z = rx * Math.sin(a + yaw), y = -Z * Math.sin(tl), z = Z * Math.cos(tl), q = f / (f + z);
      pts.push({ c: chars[i], x: cx + X * q, y: cy + y * q, q, z, a });
    }
    pts.sort((m, n) => n.z - m.z);
    g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `800 ${size}px 'Inter Tight', 'Helvetica Neue', Arial, sans-serif`;
    for (const o of pts) {
      let ang = Math.atan2(-Math.cos(o.a + yaw) * Math.sin(tl), -Math.sin(o.a + yaw));
      if (ang > Math.PI / 2) ang -= Math.PI; else if (ang < -Math.PI / 2) ang += Math.PI;
      const v = Math.round(255 * gain * (0.22 + 0.78 * (1 - o.z / rx) / 2));
      g.save(); g.translate(o.x, o.y); g.rotate(ang); g.scale(o.q * SQ, o.q); g.fillStyle = `rgb(${v},${v},${v})`; g.fillText(o.c, 0, 0); g.restore();
    }
  }

  buildOrbit(t) {
    const mw = Math.ceil(this.w / 2), mh = Math.ceil(this.h / 2);
    if (!this.oc) { this.oc = document.createElement('canvas'); this.og = this.oc.getContext('2d', { willReadFrequently: true }); this.spin = 0; this.ot = t; }
    if (this.oc.width !== mw || this.oc.height !== mh) { this.oc.width = mw; this.oc.height = mh; }
    const dt = Math.min(0.05, Math.max(0, t - this.ot)); this.ot = t;
    this.spin += dt * (0.16 - 0.11 * this.pull);
    const g = this.og, narrow = this.w < 700;
    g.fillStyle = '#000'; g.fillRect(0, 0, mw, mh);
    this.orbitRing(g, mw, mh, 'WELCOME TO JENSEITS — '.repeat(narrow ? 2 : 3), mw * (narrow ? 0.44 : 0.38), 0.4, this.spin, 1, 1);
    this.orbitRing(g, mw, mh, 'LOOK HERE · '.repeat(narrow ? 2 : 3), mw * (narrow ? 0.25 : 0.21), -0.5, this.spin * 1.3, -1, 0.85);
    const d = g.getImageData(0, 0, mw, mh).data;
    if (!this.om || this.om.length !== mw * mh) this.om = new Float32Array(mw * mh);
    for (let i = 0; i < this.om.length; i++) this.om[i] = d[i * 4] / 255;
    this.omw = mw; this.omh = mh;
  }

  lumFlow(x, y, t) {''')
    a = "    const sc = this.scene(), ring = sc === 'ring', flow = sc === 'flow', work = sc === 'work';\n"
    assert s.count(a) == 1
    s = s.replace(a, a + "    const orb = flow && this.props.orbit === 'twin';\n    if (orb) this.buildOrbit(t);\n    const om = orb ? this.om : null, omw = this.omw, omh = this.omh;\n")
    a = "        let L = ring ? this.lumRing(x, yc, t) : flow ? this.lumFlow(x, yc, t) : work ? this.lumWork(x, yc, t) : this.lumSouls(x, yc, t);\n"
    assert s.count(a) == 1
    s = s.replace(a, a + "        if (om && x >= 0 && x < this.w) L = Math.max(L, 0.05 + om[Math.min(omh - 1, yc >> 1) * omw + (x >> 1)] * 0.66);\n")
    open(p, 'w').write(s)
