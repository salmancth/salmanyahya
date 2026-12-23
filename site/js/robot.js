/* The robot on the start page and in the robot lab: a small WebGL2 scene without libraries.
   A picture in the page shows the same scene until this starts, and stays if WebGL2 is missing.
   With data-play on the stage, js/play.js decides where the arm and the blocks are. */
(() => {
  const stage = document.querySelector('.stage'); if (!stage) return;
  const btn = stage.querySelector('.pause'), calm = matchMedia('(prefers-reduced-motion: reduce)').matches, play = 'play' in stage.dataset;
  const cv = document.createElement('canvas'); cv.setAttribute('aria-hidden', 'true');
  const gl = cv.getContext('webgl2', { alpha: true, antialias: true });
  if (!gl) return;

  /* ---------- small matrix kit (column-major) ---------- */
  const mul = (a, b) => { const o = new Float32Array(16); for (let c = 0; c < 4; c++) for (let r = 0; r < 4; r++) o[c * 4 + r] = a[r] * b[c * 4] + a[4 + r] * b[c * 4 + 1] + a[8 + r] * b[c * 4 + 2] + a[12 + r] * b[c * 4 + 3]; return o; };
  const T = (x, y, z) => [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, x, y, z, 1];
  const RX = a => { const c = Math.cos(a), s = Math.sin(a); return [1, 0, 0, 0, 0, c, s, 0, 0, -s, c, 0, 0, 0, 0, 1]; };
  const RY = a => { const c = Math.cos(a), s = Math.sin(a); return [c, 0, -s, 0, 0, 1, 0, 0, s, 0, c, 0, 0, 0, 0, 1]; };
  const RZ = a => { const c = Math.cos(a), s = Math.sin(a); return [c, s, 0, 0, -s, c, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]; };
  const chain = (...m) => m.reduce(mul);
  const norm = v => { const l = Math.hypot(...v); return v.map(x => x / l); };
  const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
  const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
  const look = (e, c) => { const z = norm(e.map((v, i) => v - c[i])), x = norm(cross([0, 1, 0], z)), y = cross(z, x);
    return [x[0], y[0], z[0], 0, x[1], y[1], z[1], 0, x[2], y[2], z[2], 0, -dot(x, e), -dot(y, e), -dot(z, e), 1]; };
  const persp = (f, a, n, r) => { const t = 1 / Math.tan(f / 2); return [t / a, 0, 0, 0, 0, t, 0, 0, 0, 0, (r + n) / (n - r), -1, 0, 0, 2 * r * n / (n - r), 0]; };
  const ortho = (s, n, r) => [1 / s, 0, 0, 0, 0, 1 / s, 0, 0, 0, 0, -2 / (r - n), 0, 0, 0, -(r + n) / (r - n), 1];
  const lin = h => [1, 3, 5].map(i => (parseInt(h.slice(i, i + 2), 16) / 255) ** 2.2);

  /* ---------- shapes: a convex outline, extruded with rounded edges ---------- */
  const arc = (x, y, r, a, b, n) => Array.from({ length: n + 1 }, (_, i) => { const t = a + (b - a) * i / n; return [x + r * Math.cos(t), y + r * Math.sin(t), Math.cos(t), Math.sin(t)]; });
  const circle = r => arc(0, 0, r, 0, Math.PI * 2, 48);
  const rrect = (w, h, r) => { const x = w / 2 - r, y = h / 2 - r, q = Math.PI / 2; return [...arc(x, y, r, 0, q, 5), ...arc(-x, y, r, q, 2 * q, 5), ...arc(-x, -y, r, 2 * q, 3 * q, 5), ...arc(x, -y, r, 3 * q, 4 * q, 5)]; };
  const hull = (L, a, b) => { const t = Math.acos((a - b) / L); return [...arc(0, 0, a, t, 2 * Math.PI - t, 28), ...arc(L, 0, b, -t, t, 20)]; };
  const solid = (out, hd, bev, seg = 4, cx = 0) => {
    const v = [], ix = [], n = out.length, rings = [];
    for (let k = seg; k >= 0; k--) rings.push([k / seg * Math.PI / 2, 1]); for (let k = 0; k <= seg; k++) rings.push([k / seg * Math.PI / 2, -1]);
    rings.forEach(([t, s]) => out.forEach(([x, y, nx, ny]) => { const i = bev * (1 - Math.cos(t)), c = Math.cos(t), z = Math.sin(t); v.push(x - nx * i, y - ny * i, s * (hd - bev + bev * z), nx * c, ny * c, s * z); }));
    for (let r = 0; r < rings.length - 1; r++) for (let i = 0; i < n; i++) { const j = (i + 1) % n, a = r * n + i, b = r * n + j, c = a + n, d = b + n; ix.push(a, c, b, b, c, d); }
    [[0, 1], [rings.length - 1, -1]].forEach(([r, s]) => { const m = v.length / 6; v.push(cx, 0, s * hd, 0, 0, s); for (let i = 0; i < n; i++) ix.push(m, r * n + i, r * n + (i + 1) % n); });
    return mesh(new Float32Array(v), new Uint16Array(ix));
  };
  const mesh = (v, ix, use = gl.STATIC_DRAW) => {
    const vao = gl.createVertexArray(), vb = gl.createBuffer(); gl.bindVertexArray(vao);
    gl.bindBuffer(gl.ARRAY_BUFFER, vb); gl.bufferData(gl.ARRAY_BUFFER, v, use);
    gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, ix, gl.STATIC_DRAW);
    gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 3, gl.FLOAT, false, 24, 0); gl.enableVertexAttribArray(1); gl.vertexAttribPointer(1, 3, gl.FLOAT, false, 24, 12);
    gl.bindVertexArray(null); return { vao, vb, n: ix.length };
  };

  /* ---------- shaders ---------- */
  const VS = `#version 300 es
layout(location=0) in vec3 p; layout(location=1) in vec3 n; uniform mat4 VP,M,LV; out vec3 wp,wn,lp,ln; out vec4 sp;
void main(){ vec4 w=M*vec4(p,1.); wp=w.xyz; wn=mat3(M)*n; lp=p; ln=n; sp=LV*vec4(wp+wn*.02,1.); gl_Position=VP*w; }`;
  const SHADOW = `float shade(vec4 s,float w){ vec3 q=s.xyz*.5+.5; q.z-=.0012; float a=0.; float t=w/float(textureSize(uS,0).x);
 float r=6.283*fract(52.98*fract(dot(gl_FragCoord.xy,vec2(.0671,.00584)))); mat2 m=mat2(cos(r),sin(r),-sin(r),cos(r));
 for(int i=0;i<16;i++){ float f=float(i)+.5,g=f*2.39996; a+=texture(uS,vec3(q.xy+m*vec2(cos(g),sin(g))*sqrt(f/16.)*t,q.z)); } return a/16.; }`;
  const FS = `#version 300 es
precision highp float; precision highp sampler2DShadow; in vec3 wp,wn,lp,ln; in vec4 sp; out vec4 o;
uniform vec3 uC,uT,uE,uL,uG; uniform vec4 uF; uniform vec2 uP; uniform sampler2D uA; uniform sampler2DShadow uS;
${SHADOW}
float label(vec2 uv,float row){ if(uv.x<0.||uv.x>1.||uv.y<0.||uv.y>1.) return 0.; return texture(uA,vec2(uv.x,(row+1.-uv.y)/7.)).r; }
void main(){
 vec3 N=normalize(wn),V=normalize(uE-wp),H=normalize(uL+V),C=uC; float rough=uF.x,kind=uF.y,glow=uF.z,row=uF.w,em=0.,halo=0.;
 float front=smoothstep(.6,.95,abs(ln.z));
 if(kind==1.&&ln.z>.0){                                   /* block: name to the left, light channel to the right */
  C=mix(C,uT,label(vec2(lp.x/1.7+.5,lp.y/.36+.5),row)*front);
  float d=abs(lp.x-.69)-.026,ch=1.-smoothstep(-.006,.006,d); float run=exp(-pow((wp.y-uP.x)*3.2,2.))*uP.y;
  C=mix(C,vec3(.012,.03,.04),ch*front); em=ch*front*(glow*.8+run*glow*1.6); halo=exp(-max(d,0.)*13.)*front*glow*(.13+run*.5)*(1.-ch); }
 if(kind==4.) C=mix(C,uT,label(vec2(lp.x*sign(ln.z)/1.7+.5,lp.y/.36+.5),row)*front+label(vec2(lp.x/1.7+.5,.5-lp.z/.36),row)*smoothstep(.6,.95,ln.y));
 if(kind==2.) C=mix(C,uT,label(vec2((lp.x-1.28)*sign(ln.z)/1.15+.5,lp.y/.34+.5),row)*front);
 if(kind==3.) em=glow;
 float nl=max(dot(N,uL),0.),s=nl>0.?shade(sp,5.):0.,up=N.y*.5+.5;
 vec3 amb=mix(vec3(.40,.43,.46),vec3(.68,.70,.71),up); float fill=max(dot(N,normalize(vec3(.8,.25,.6))),0.);
 vec3 c=C*(amb+vec3(1.,.985,.96)*.62*nl*s+fill*.10);
 float fr=.04+.96*pow(1.-max(dot(N,V),0.),5.); vec3 R=reflect(-V,N);
 float box=smoothstep(.35,.55,R.y)*(1.-smoothstep(.80,.97,R.y))*smoothstep(-.9,-.2,-abs(R.x+.25)); float sky=.35+.5*smoothstep(-.3,.6,R.y);
 float gl=1.-rough; c+=fr*(sky*.55+box*1.5)*gl*gl; c+=pow(max(dot(N,H),0.),mix(160.,14.,rough))*s*mix(.55,.05,rough);
 c=mix(c,uG*1.05,clamp(em,0.,1.))+uG*max(em-1.,0.)*.5+uG*halo;
 o=vec4(pow(clamp(c,0.,1.),vec3(1./2.2)),1.); }`;
  const FLOOR = `#version 300 es
precision highp float; precision highp sampler2DShadow; in vec3 wp,wn,lp,ln; in vec4 sp; out vec4 o; uniform sampler2DShadow uS; uniform vec4 uB[7]; uniform vec2 uR,uH; uniform vec4 uGl,uPl;
${SHADOW}
float box(vec2 p,vec2 b){ vec2 d=abs(p)-b; return length(max(d,0.))+min(max(d.x,d.y),0.); }
void main(){ float a=(1.-shade(sp,15.))*.20;
 for(int i=0;i<6;i++){ float h=uB[i].z; if(h<1.) a=1.-(1.-a)*(1.-.34*exp(-max(box(wp.xz-uB[i].xy,uH),0.)*(7.5/(1.+h*5.)))*(1.-h)); }
 a=1.-(1.-a)*(1.-.42*exp(-max(length(wp.xz-uB[6].xy)-uB[6].z,0.)*6.));
 vec2 e=gl_FragCoord.xy/uR; float f=smoothstep(0.,.14,e.x)*smoothstep(0.,.10,1.-e.x)*smoothstep(0.,.07,e.y);
 float g=uGl.w*exp(-max(box(wp.xz-uGl.xy,vec2(.85,.55)),0.)*2.6)*step(uGl.y+.4,wp.z)*exp(-abs(wp.x-uGl.x-.69)*2.2)*.5;
 if(uPl.w>0.){                                             /* robot lab: 200 mm grid within reach, the marked spot and a ring under the gripper */
  vec2 q=(wp.xz-uB[6].xy)/.4,w=fwidth(q),l=abs(fract(q+.5)-.5)/w; float R=length(wp.xz-uB[6].xy),px=fwidth(wp.x)+fwidth(wp.z);
  a=max(a,(1.-min(min(l.x,l.y),1.))*.20*(1.-smoothstep(4.7,4.95,R))*step(.8,R)); a=max(a,(1.-smoothstep(0.,px,abs(R-4.85)-.008))*.35);
  float t=abs(box(wp.xz-uGl.xy,vec2(.46,.36)))-.022,k=abs(length(wp.xz-uPl.xy)-.11)-.014; g=max(g,max(1.-smoothstep(0.,px,t),1.-smoothstep(0.,px,k))); }
 g*=f; a*=f;
 o=vec4(vec3(.043,.145,.188)*a*(1.-g)+vec3(1.,.357,.078)*g,a*(1.-g)+g); }`;
  const prog = (v, f) => { const p = gl.createProgram(); [[gl.VERTEX_SHADER, v], [gl.FRAGMENT_SHADER, f]].forEach(([t, s]) => { const h = gl.createShader(t); gl.shaderSource(h, s); gl.compileShader(h); if (!gl.getShaderParameter(h, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(h)); gl.attachShader(p, h); });
    gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p));
    const u = {}; for (let i = 0; i < gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); i++) { const n = gl.getActiveUniform(p, i).name; u[n.replace('[0]', '')] = gl.getUniformLocation(p, n); } return { p, u }; };
  let P, PF, PS;
  try { P = prog(VS, FS); PF = prog(VS, FLOOR); PS = prog(VS, '#version 300 es\nprecision mediump float; void main(){}'); } catch (e) { console.warn('Robot scene:', e.message); return; }

  /* ---------- the parts ---------- */
  const [BW, BH, BD] = play ? [.8, .4, .6] : [1.7, .36, 1.1], HX = play ? .3 : .46, HZ = play ? .2 : .28, L1 = 2.6, L2 = 2.45, SH = 1.15, TOOL = .66, BASE = [2.4, -.6], SPOT = [[-1.95, -.5], [.55, .9]];
  const ink = lin('#0b2530'), orange = lin('#ff5b14'), steel = lin('#aebdc3'), white = lin('#f6f8f9'), dark = lin('#16323e');
  const G = {
    block: solid(rrect(BW, BH, .05), BD / 2, .03), plate: solid(hull(L1, .47, .36), .065, .03, 4, L1 / 2), web: solid(rrect(1.5, .36, .1), .2, .03),
    fore: solid(hull(L2, .30, .17), .17, .06, 5, L2 / 2), cap: solid(circle(.27), .05, .02), cap2: solid(circle(.19), .05, .02), hub: solid(circle(.13), .06, .02), pin: solid(circle(.4), .2, .02),
    base: solid(circle(.78), .09, .03), col: solid(circle(.60), .24, .05), ring: solid(circle(.615), .03, .012), turret: solid(rrect(.86, .92, .16), .19, .05),
    wrist: solid(circle(.2), .23, .03), flange: solid(circle(.13), .13, .02), halo: solid(circle(.142), .022, .008), head: solid(rrect(HX * 2, HZ * 2, .08), .035, .015), dot: solid(circle(.055), .055, .055, 3), speck: solid(arc(0, 0, .02, 0, Math.PI * 2, 8), .02, .02, 2), cup: solid(circle(.075), .045, .015), floor: solid(rrect(60, 60, 1), .001, .0001)
  };
  const SEG = 72, RAD = 12, tube = (() => { const ix = []; for (let i = 0; i < SEG; i++) for (let j = 0; j < RAD; j++) { const k = (j + 1) % RAD, a = i * RAD + j, b = i * RAD + k; ix.push(a, a + RAD, b, b, a + RAD, b + RAD); } return mesh(new Float32Array((SEG + 1) * RAD * 6), new Uint16Array(ix), gl.DYNAMIC_DRAW); })();
  const tv = new Float32Array((SEG + 1) * RAD * 6), I = T(0, 0, 0);

  /* names on the blocks, and the mark on the arm */
  const names = JSON.parse(stage.dataset.blocks), N = names.length, skin = [[ink, white, orange], [orange, ink, white], [steel, ink, orange], [white, ink, orange], [ink, white, orange], [white, ink, orange]];
  if (play) skin.splice(0, 3, [ink, white, orange], [steel, ink, orange], [white, ink, orange]);
  const atlas = gl.createTexture(), write = () => {
    const W = 1024, R = 217, c = document.createElement('canvas'); c.width = W; c.height = R * 7; const x = c.getContext('2d'); x.fillStyle = '#000'; x.fillRect(0, 0, W, R * 7); x.fillStyle = x.strokeStyle = '#fff'; x.textBaseline = 'middle';
    x.font = '640 118px Archivo, Arial, sans-serif'; if ('fontStretch' in x) x.fontStretch = 'semi-expanded';
    names.forEach((n, i) => { x.save(); x.translate(play ? W / 2 : 62, R * (i + .5) + 6); if (play) x.textAlign = 'center'; const s = Math.min(1, 790 / x.measureText(n).width); x.scale(s, 1); x.fillText(n, 0, 0); x.restore(); });
    x.font = '640 128px Archivo, Arial, sans-serif'; x.textAlign = 'center'; x.fillText('Salman Yahya', W / 2, R * 6.5 + 6, 980);
    gl.bindTexture(gl.TEXTURE_2D, atlas); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, c); gl.generateMipmap(gl.TEXTURE_2D);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
    const an = gl.getExtension('EXT_texture_filter_anisotropic'); if (an) gl.texParameterf(gl.TEXTURE_2D, an.TEXTURE_MAX_ANISOTROPY_EXT, 8);
  };

  /* light and its shadow map */
  const SM = matchMedia('(max-width:899px)').matches ? 1024 : 2048, sun = norm([-.42, .80, .50]), smap = gl.createTexture(), sfb = gl.createFramebuffer();
  gl.bindTexture(gl.TEXTURE_2D, smap); gl.texStorage2D(gl.TEXTURE_2D, 1, gl.DEPTH_COMPONENT24, SM, SM);
  [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE], [gl.TEXTURE_COMPARE_MODE, gl.COMPARE_REF_TO_TEXTURE], [gl.TEXTURE_COMPARE_FUNC, gl.LEQUAL]].forEach(([a, b]) => gl.texParameteri(gl.TEXTURE_2D, a, b));
  gl.bindFramebuffer(gl.FRAMEBUFFER, sfb); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.DEPTH_ATTACHMENT, gl.TEXTURE_2D, smap, 0); gl.drawBuffers([gl.NONE]); gl.readBuffer(gl.NONE); gl.bindFramebuffer(gl.FRAMEBUFFER, null);
  const mid = [.4, 1.7, 0], LV = mul(ortho(4.6, 1, 22), look(mid.map((v, i) => v + sun[i] * 11), mid));

  /* ---------- the work: pick from one stack, build the other ---------- */
  const polar = ([x, z]) => { const a = x - BASE[0], b = z - BASE[1]; return { r: Math.hypot(a, b), yaw: Math.atan2(-b, a) }; };
  const at = SPOT.map(polar), rest = { r: 2.75, yaw: -2.78, h: 3.05 };
  const q = t => { t = Math.max(0, Math.min(1, t)); return t * t * t * (t * (6 * t - 15) + 10); }, mix = (a, b, k) => a + (b - a) * k;
  const blocks = names.map((_, i) => ({ i, x: 0, y: 0, z: 0, lit: 0 })), stacks = [[], []];
  const lay = () => stacks.forEach((s, k) => s.forEach((b, i) => { b.x = SPOT[k][0]; b.z = SPOT[k][1]; b.y = BH * (i + .5); }));
  const start = calm ? N : 3; for (let i = N - 1; i >= start; i--) stacks[0].push(blocks[i]); for (let i = 0; i < start; i++) stacks[1].push(blocks[i]); lay();
  stacks[1].forEach(b => { b.lit = 1; });
  /* robot lab: positions in mm in the robot's own frame, x forward, y left, z up */
  const MM = 500, where = p => [BASE[0] - p[0] / MM, p[2] / MM, BASE[1] + p[1] / MM];
  const ext = { blocks: names.map(() => [0, 0, 0]), tcp: [1400, 0, 900], on: false, points: [], trace: [], spot: [1200, 0, 0], az: .42, el: .5, frame: null, after: null };
  const follow = dt => {
    const go = ext.frame ? ext.frame(dt) : false, p = where(ext.tcp), k = polar([p[0], p[2]]); pose = { ...k, h: p[1] + TOOL };
    blocks.forEach((b, i) => { const w = where(ext.blocks[i]); b.x = w[0]; b.y = w[1] + BH / 2; b.z = w[2]; }); const g = grip; grip += ((ext.on ? 1 : 0) - grip) * (1 - Math.exp(-dt * 12)); return go || Math.abs(g - grip) > .002;
  };
  let to = 1, pose = { ...rest }, job = null, t = 0, held = null, clock = 0, beam = -9, grip = 0;
  const plan = () => {
    const S = 1 - to, a = stacks[S], b = stacks[to]; t = 0;
    if (!a.length) { job = { show: true, from: { ...pose }, end: to === 1 ? 6.2 : 1.6 }; if (to === 1) beam = -.4; return; }
    const top = Math.max(a.length, b.length) * BH;
    job = { from: { ...pose }, S, A: at[S], B: at[to], h1: top + TOOL + .24, hp: a.length * BH + TOOL, h2: Math.max(a.length - 1, b.length) * BH + BH + TOOL + .28, hd: (b.length + 1) * BH + TOOL, end: 3.9 };
    job.h1 = Math.max(job.h1, job.hp + .1);
  };
  const work = dt => {
    clock += dt; if (!job) plan(); t += dt; const j = job, w = (a, b) => q((t - a) / (b - a)), f = j.from;
    if (j.show) { const k = w(.05, 1.5); pose = { r: mix(f.r, rest.r, k), yaw: mix(f.yaw, rest.yaw, k), h: mix(f.h, rest.h, w(0, 1.1)) }; }
    else {
      const k1 = w(.22, 1.3), k2 = w(2.15, 3.35);
      pose.r = mix(mix(f.r, j.A.r, k1), j.B.r, k2); pose.yaw = mix(mix(f.yaw, j.A.yaw, k1), j.B.yaw, k2);
      pose.h = t < 1.8 ? mix(mix(f.h, j.h1, w(0, .6)), j.hp, w(.98, 1.62)) : mix(mix(j.hp, j.h2, w(1.8, 2.5)), j.hd, w(2.95, 3.68));
      if (t >= 1.72 && t < 3.78 && !held && stacks[j.S].length && !j.done) held = stacks[j.S].pop();
      if (t >= 3.78 && held) { stacks[to].push(held); held = null; j.done = true; lay(); if (to === 1) beam = -.4; }
    }
    if (held) { held.x = BASE[0] + pose.r * Math.cos(pose.yaw); held.z = BASE[1] - pose.r * Math.sin(pose.yaw); held.y = pose.h - TOOL - BH / 2; }
    blocks.forEach(b => { const on = stacks[1].includes(b) ? 1 : 0; b.lit += (on - b.lit) * (1 - Math.exp(-dt * (on ? 5 : 9))); });
    grip += ((held ? 1 : 0) - grip) * (1 - Math.exp(-dt * 12)); beam += dt * 2.1; if (j.show && to === 1 && beam > BH * N + .9) beam = -.4;
    if (t >= j.end) { if (j.show) to = 1 - to; job = null; }
  };

  /* ---------- picture ---------- */
  let cam = null, mx = 0, my = 0, cx = 0, cy = 0, scale = Math.min(devicePixelRatio || 1, 2), W = 0, Ht = 0;
  const list = [], put = (g, m, c, rough, o = {}) => list.push({ g, m, c, rough, ...o });
  const build = () => {
    list.length = 0; const up = RX(-Math.PI / 2), B = T(BASE[0], 0, BASE[1]), cyl = (g, y, c, r, o) => put(g, chain(B, T(0, y, 0), up), c, r, o);
    cyl(G.base, .09, ink, .55); cyl(G.col, .40, ink, .45); cyl(G.ring, .30, orange, .4);
    const Y = mul(B, RY(pose.yaw)), dx = pose.r, dy = pose.h - SH, d = Math.min(Math.hypot(dx, dy), L1 + L2 - .01), base = Math.atan2(dy, dx);
    const a = base + Math.acos((L1 * L1 + d * d - L2 * L2) / (2 * L1 * d)), ex = L1 * Math.cos(a), ey = SH + L1 * Math.sin(a), b = Math.atan2(SH + d * Math.sin(base) - ey, d * Math.cos(base) - ex);
    put(G.turret, chain(Y, T(0, .98, 0)), ink, .45);
    const A = chain(Y, T(0, SH, 0), RZ(a)), F = chain(Y, T(ex, ey, 0), RZ(b));
    [-1, 1].forEach(s => { put(G.plate, chain(A, T(0, 0, s * .285)), orange, .28, { kind: 2, row: 6, tc: ink }); put(G.cap, chain(A, T(0, 0, s * .37)), ink, .35); put(G.hub, chain(A, T(0, 0, s * .40)), steel, .25);
      put(G.cap2, chain(A, T(L1, 0, s * .37)), ink, .35); put(G.cup, chain(A, T(L1, 0, s * .41)), steel, .25); });
    put(G.web, chain(A, T(1.22, 0, 0)), dark, .5); put(G.fore, F, orange, .28); put(G.pin, F, ink, .4);
    const X = chain(Y, T(pose.r, pose.h, 0)); put(G.wrist, X, ink, .35); [-1, 1].forEach(s => put(G.cup, chain(X, T(0, 0, s * .24)), steel, .25));
    const Q = T(BASE[0] + pose.r * Math.cos(pose.yaw), pose.h, BASE[1] - pose.r * Math.sin(pose.yaw)), v = (g, y, c, r, o) => put(g, chain(Q, T(0, y, 0), up), c, r, o);
    v(G.flange, -.28, steel, .3); v(G.halo, -.36, dark, .4, { kind: 3, glow: grip, gc: orange }); v(G.head, -.46, ink, .4);
    [[-1, -1], [1, -1], [-1, 1], [1, 1]].map(([x, z]) => [x * (HX - .12), z * (HZ - .1)]).forEach(([x, z]) => put(G.cup, chain(Q, T(x, -.575 - .03 * (1 - grip) + .015, z), up), dark, .7));
    /* hose along the back of the arm, in the plane of the arm */
    const n1 = [-Math.sin(a), Math.cos(a)], n2 = [-Math.sin(b), Math.cos(b)], on = (k, o) => [ex + L2 * k * Math.cos(b) + n2[0] * o, ey + L2 * k * Math.sin(b) + n2[1] * o], sag = .12 * Math.sin(b - a);
    const pt = [[-.40, .80], [-.52, 1.15], [L1 * .5 * Math.cos(a) + n1[0] * .56, SH + L1 * .5 * Math.sin(a) + n1[1] * .56], [ex + (n1[0] + n2[0]) * .34, ey + (n1[1] + n2[1]) * .34 - sag], on(.38, .36), on(.56, .20)], e = [pt[0], ...pt, pt[5]];
    const cr = u => { const k = Math.min(4, Math.floor(u * 5)), s = u * 5 - k; return [0, 1].map(i => { const [p, p1, p2, p3] = [e[k][i], e[k + 1][i], e[k + 2][i], e[k + 3][i]]; return .5 * (2 * p1 + (p2 - p) * s + (2 * p - 5 * p1 + 4 * p2 - p3) * s * s + (3 * p1 - p - 3 * p2 + p3) * s * s * s); }); };
    for (let i = 0; i <= SEG; i++) { const p = cr(i / SEG), f = cr(Math.min(1, i / SEG + .01)), g = cr(Math.max(0, i / SEG - .01)), l = Math.hypot(f[0] - g[0], f[1] - g[1]) || 1, nx = -(f[1] - g[1]) / l, ny = (f[0] - g[0]) / l;
      for (let j = 0; j < RAD; j++) { const h = j / RAD * Math.PI * 2, c = Math.cos(h), s = Math.sin(h); tv.set([p[0] + nx * c * .05, p[1] + ny * c * .05, s * .05, nx * c, ny * c, s], (i * RAD + j) * 6); } }
    gl.bindBuffer(gl.ARRAY_BUFFER, tube.vb); gl.bufferSubData(gl.ARRAY_BUFFER, 0, tv); put(tube, Y, ink, .6);
    blocks.forEach(k => put(G.block, T(k.x, k.y, k.z), skin[k.i][0], .42, { kind: play ? 4 : 1, row: k.i, tc: skin[k.i][1], gc: skin[k.i][2], glow: k.lit }));
    if (play) { ext.points.forEach(p => put(G.dot, T(...where(p)), orange, .3, { flat: true })); ext.trace.forEach(p => put(G.speck, T(...where(p)), orange, .6, { flat: true })); }
  };
  const draw = () => {
    build(); const asp = W / Ht, fov = .384, D = Math.max((play ? 5.9 : 4.75) / (2 * Math.tan(fov / 2)), (play ? 6.7 : 6.15) / (2 * Math.tan(fov / 2) * asp));
    const az = play ? ext.az : .28 + .025 * Math.sin(clock * .35) + cx * .2, el = play ? ext.el : .19 + cy * .07, tgt = play ? [.25, 1.62, -.4] : [.30, 1.92, 0], eye = [tgt[0] + D * Math.sin(az) * Math.cos(el), tgt[1] + D * Math.sin(el), tgt[2] + D * Math.cos(az) * Math.cos(el)], LK = look(eye, tgt), VP = mul(persp(fov, asp, 4, 60), LK); cam = { eye, LK, VP, asp, t: Math.tan(fov / 2) };
    gl.enable(gl.DEPTH_TEST); gl.disable(gl.BLEND);
    gl.bindFramebuffer(gl.FRAMEBUFFER, sfb); gl.viewport(0, 0, SM, SM); gl.clear(gl.DEPTH_BUFFER_BIT); gl.useProgram(PS.p); gl.uniformMatrix4fv(PS.u.VP, false, LV);
    list.forEach(o => { if (o.flat) return; gl.uniformMatrix4fv(PS.u.M, false, o.m); gl.bindVertexArray(o.g.vao); gl.drawElements(gl.TRIANGLES, o.g.n, gl.UNSIGNED_SHORT, 0); });
    gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.viewport(0, 0, W, Ht); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, smap); gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, atlas);
    gl.useProgram(PF.p); gl.depthMask(false); gl.uniformMatrix4fv(PF.u.VP, false, VP); gl.uniformMatrix4fv(PF.u.LV, false, LV); gl.uniformMatrix4fv(PF.u.M, false, new Float32Array(RX(-Math.PI / 2))); gl.uniform1i(PF.u.uS, 1); gl.uniform2f(PF.u.uR, W, Ht);
    gl.uniform4fv(PF.u.uB, [...blocks.flatMap(b => [b.x, b.z, Math.max(0, b.y - BH / 2), 0]), ...Array((6 - N) * 4).fill(9), BASE[0], BASE[1], .78, 0]); const low = stacks[1][0], spot = where(ext.spot), under = where(ext.tcp); gl.uniform2f(PF.u.uH, BW / 2 - .05, BD / 2 - .05);
    if (play) gl.uniform4f(PF.u.uGl, spot[0], spot[2], 0, 0); else gl.uniform4f(PF.u.uGl, SPOT[1][0], SPOT[1][1], 0, low ? low.lit * .3 : 0); gl.uniform4f(PF.u.uPl, under[0], under[2], 0, play ? 1 : 0);
    gl.bindVertexArray(G.floor.vao); gl.drawElements(gl.TRIANGLES, G.floor.n, gl.UNSIGNED_SHORT, 0); gl.depthMask(true);
    const u = P.u; gl.useProgram(P.p); gl.uniformMatrix4fv(u.VP, false, VP); gl.uniformMatrix4fv(u.LV, false, LV); gl.uniform3fv(u.uE, eye); gl.uniform3fv(u.uL, sun); gl.uniform1i(u.uA, 0); gl.uniform1i(u.uS, 1); gl.uniform2f(u.uP, beam, calm && !raf ? 0 : 1);
    list.forEach(o => { gl.uniformMatrix4fv(u.M, false, o.m); gl.uniform3fv(u.uC, o.c); gl.uniform3fv(u.uT, o.tc || ink); gl.uniform3fv(u.uG, o.gc || orange); gl.uniform4f(u.uF, o.rough, o.kind || 0, o.glow || 0, o.row || 0); gl.bindVertexArray(o.g.vao); gl.drawElements(gl.TRIANGLES, o.g.n, gl.UNSIGNED_SHORT, 0); });
    gl.bindVertexArray(null); if (play && ext.after) ext.after();
  };

  /* ---------- running it ---------- */
  let raf = 0, last = 0, seen = true, user = calm && !play, slow = 0, frames = 0, lost = false;
  const size = () => { const r = stage.getBoundingClientRect(), w = Math.round(r.width * scale), h = Math.round(r.height * scale); if (!w || !h || (w === W && h === Ht)) return; cv.width = W = w; cv.height = Ht = h; ext.dirty = true; if (!raf) draw(); };
  /* weak graphics card: fewer pixels, same motion. If that does not help, the screen itself is slow, so go back to full sharpness. */
  let tried = 0, settled = false;
  const adapt = ms => {
    if (settled || ++frames < 10) return; slow += ms; if (frames < 50) return; const avg = slow / 41; frames = slow = 0;
    if (tried && avg > tried * .9) { scale /= .75; settled = true; size(); } else if (avg > 26 && scale > .7) { tried = avg; scale *= .75; size(); } else tried = 0;
  };
  const tick = now => {
    const ms = now - last, dt = Math.min(.05, ms / 1000); last = now; if (play) { if (follow(dt) || ext.dirty) { ext.dirty = false; draw(); } else frames = slow = 0; adapt(ms); raf = requestAnimationFrame(tick); return; }
    work(dt); const k = 1 - Math.exp(-dt * 3.5); cx += (mx - cx) * k; cy += (my - cy) * k; draw();
    adapt(ms);
    raf = requestAnimationFrame(tick);
  };
  const run = () => { const on = seen && !user && !document.hidden && !lost; if (on && !raf) { last = performance.now(); frames = 0; raf = requestAnimationFrame(tick); } if (!on && raf) { cancelAnimationFrame(raf); raf = 0; } };
  const label = () => { stage.classList.toggle('paused', user); btn.setAttribute('aria-label', user ? btn.dataset.play : btn.dataset.pause); };
  const go = () => {
    write(); stage.append(cv); if (play) follow(0); size(); draw(); stage.classList.add('on'); if (btn) { btn.hidden = false; label(); }
    new ResizeObserver(size).observe(stage); new IntersectionObserver(e => { seen = e[0].isIntersecting; run(); }).observe(stage); document.addEventListener('visibilitychange', run);
    if (btn) btn.addEventListener('click', () => { user = !user; label(); run(); });
    cv.addEventListener('webglcontextlost', () => { lost = true; run(); stage.classList.remove('on'); if (btn) btn.hidden = true; });
    if (!play && matchMedia('(hover:hover) and (pointer:fine)').matches) { const hero = stage.closest('.hero');
      hero.addEventListener('pointermove', e => { mx = e.clientX / innerWidth * 2 - 1; my = e.clientY / innerHeight * 2 - 1; }); hero.addEventListener('pointerleave', () => { mx = my = 0; }); }
    run();
  };
  setTimeout(go, 0); document.fonts.load('640 100px Archivo', 'Säker').then(() => { write(); ext.dirty = true; if (!raf && W) draw(); }, () => {});   // the names are redrawn when the typeface has arrived
  if (play) stage.scene = Object.assign(ext, {
    project: p => { const w = where(p), m = cam.VP, c = i => m[i] * w[0] + m[4 + i] * w[1] + m[8 + i] * w[2] + m[12 + i]; return [(c(0) / c(3) * .5 + .5) * 100, (.5 - c(1) / c(3) * .5) * 100]; },           // percent of the picture
    ray: (u, v) => { const x = (u * 2 - 1) * cam.t * cam.asp, y = (1 - v * 2) * cam.t, k = cam.LK, d = [0, 1, 2].map(i => k[i * 4] * x + k[i * 4 + 1] * y - k[i * 4 + 2]), e = cam.eye;
      return { from: [(BASE[0] - e[0]) * MM, (e[2] - BASE[1]) * MM, e[1] * MM], dir: [-d[0], d[2], d[1]] }; }
  }); else stage.scene = { blocks, stacks, step: dt => { work(dt); return { pose, held, to }; }, draw };          // used by the automated test
})();
