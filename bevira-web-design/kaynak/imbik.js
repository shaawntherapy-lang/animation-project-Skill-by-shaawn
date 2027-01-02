/**
 * Imbik: a rose still in three parts on one line. The pot holds petals, the
 * vat cools the steam, the flask takes the water. The part under the pointer
 * opens: its top rises off it, and the other two answer after it, less.
 */
const {
  Cam, circ, clamp, facing, fit, hull, open, poly, proj, ringAt, run,
  tdone, tset, tval, tween, disposer, mk, place, pointer, reflect, register, solid, put,
} = HL;
const AD = ["pot", "vat", "flask"];
/** A ring moved to (cx, cy). */
const at = (ring, cx, cy) => ring.map((q) => ({ u: q.u + cx, v: q.v + cy, nu: q.nu, nv: q.nv }));
/** Each part: centre along the screen's horizontal, its fixed tiers and its moving tiers, each tier [r at foot, r at top, z0, z1]. */
const PARTS = [
  { d: -50, still: [[25, 25, 0, 9], [21, 23, 9, 38]], lid: [[23, 12, 38, 54], [6, 5, 54, 62]], rest: 9, up: 24, seed: 15 },
  { d: 8, still: [[20, 21, 0, 30]], lid: [[21, 21, 30, 34]], rest: 3, up: 15, seed: 10 },
  { d: 53, still: [[13, 13, 0, 24], [13, 5, 24, 32], [4.4, 4.4, 32, 37]], lid: [[5.4, 5.4, 37, 45]], rest: 4, up: 16, seed: 0 },
];
function mount({ stage, svg, read }, value) {
  const bag = disposer();
  let reach = value;
  const C = Cam(45, 0.5, 1.72);
  fit(C, [[-76, 50, 0], [67, -53, 0], [-50, 50, 88], [-25, 75, 0], [53, -53, 62]], 200, 168);
  const P = proj(C), front = facing(C), g = mk("g", {}, svg);
  /** A round tier that may taper: the hull of its two rings, and a crease inside the top. */
  const tier = (p, [r0, r1, z0, z1], dz) => {
    const foot = at(circ(r0, 56), p.d, -p.d), top = at(circ(r1, 56), p.d, -p.d), inner = at(circ(Math.max(1, r1 - 1.6), 56), p.d, -p.d);
    return {
      sil: poly(hull(ringAt(P, foot, z0 + dz).concat(ringAt(P, top, z1 + dz)))),
      crease: poly(ringAt(P, inner, z1 + dz)),
    };
  };
  for (const p of PARTS) reflect(svg, g, P, front, at(circ(p.still[0][0], 40), p.d, -p.d), 0, 12);
  // the pipe lies behind the parts: from the cap's shoulder to the vat, from the vat to the flask
  const pipes = [0, 1].map(() => mk("path", { class: "nf" }, g));
  const pipe2 = [0, 1].map(() => mk("path", { class: "nf lo" }, g));
  const parts = PARTS.map((p) => {
    const grp = mk("g", {}, g), still = p.still.map((t) => { const s = solid(grp); put(s, tier(p, t, 0)); return s; });
    // what the open part shows: petals in the pot, rings of coil in the vat
    const dots = [];
    const zt = p.still[p.still.length - 1][3], R = p.still[p.still.length - 1][1];
    for (let k = 0; k < p.seed; k++) {
      const a = k * 2.4, r = Math.sqrt((k + 0.5) / p.seed) * (R - 5), q = P(p.d + Math.cos(a) * r, -p.d + Math.sin(a) * r, zt);
      const el = mk("circle", { r: 1.5, class: "dot " + (k % 3 ? "off" : "m") }, grp); place(el, q); dots.push(el);
    }
    const lid = p.lid.map(() => solid(grp));
    return { p, still, lid, dots, z: tween(p.rest) };
  });
  const X = PARTS.map((p) => P(p.d, -p.d, 0)[0]);
  let last = "";
  function draw(now) {
    const dz = parts.map((a) => tval(a.z, now)), key = dz.map((v) => v.toFixed(2)).join();
    if (key === last) return;
    last = key;
    parts.forEach((a, i) => a.lid.forEach((s, k) => put(s, tier(a.p, a.p.lid[k], dz[i]))));
    const A = (i, z) => P(PARTS[i].d, -PARTS[i].d, z);
    const bend = (a, b, h) => { const o = []; for (let k = 0; k <= 24; k++) { const t = k / 24, s = t * t * (3 - 2 * t); o.push([a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * s - Math.sin(Math.PI * t) * h]); } return o; };
    const run1 = bend(A(0, 58 + dz[0]), A(1, 34 + dz[1]), 20), run2 = bend(A(1, 12), A(2, 34), 0);
    const low = (pts) => pts.map(([x, y]) => [x, y + 3.4]);
    pipes[0].setAttribute("d", open(run1)); pipe2[0].setAttribute("d", open(low(run1)));
    pipes[1].setAttribute("d", open(run2)); pipe2[1].setAttribute("d", open(low(run2)));
  }
  const B = register(stage, (_dt, now) => { draw(now); return parts.some((a) => !tdone(a.z, now)); });
  bag.add(B.unregister);
  let act = -2;
  function pick(i) {
    if (i === act) return;
    const now = performance.now(), from = i < 0 ? Math.max(0, act) : i;
    act = i;
    parts.forEach((a, k) => {
      const far = Math.abs(k - from), to = i < 0 ? a.p.rest : k === i ? a.p.rest + (a.p.up - a.p.rest) * reach : a.p.rest * 0.4;
      tset(a.z, to, now, far * 55);
      a.lid[0].sil.classList.toggle("hi", i < 0 ? k === 0 : k === i);
    });
    read.textContent = i < 0 ? "rest" : AD[i];
    B.wake();
  }
  pick(-1);
  const near = ([x]) => { let b = 0; X.forEach((v, k) => { if (Math.abs(v - x) < Math.abs(X[b] - x)) b = k; }); return clamp(b, 0, 2); };
  bag.add(pointer(stage, { move: (p) => pick(p[1] < 40 || p[1] > 290 ? -1 : near(p)), leave: () => pick(-1) }));
  bag.add(() => svg.replaceChildren());
  return { set: (v) => { reach = v; }, destroy: bag.dispose };
}
hairline({
  name: "imbik",
  means: "A rose still: petals in the pot, steam through the vat, water in the flask. The part under the pointer opens.",
  rules: [2, 5, 6, 9],
  range: [0.4, 1, 1.3],
  tour: [[110, 170], [215, 180], [305, 190], null],
  mount,
});
