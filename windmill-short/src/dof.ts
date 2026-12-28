// Shallow focus: the scene renders to a texture with depth, then everything away from the focus distance is blurred.
import * as THREE from "three";
const N = 28, TAPS = Array.from({ length: N }, (_, i) => { const a = i * 2.39996, r = Math.sqrt((i + 0.5) / N); return `vec2(${(Math.cos(a) * r).toFixed(4)},${(Math.sin(a) * r).toFixed(4)})`; });
export function makeDof() {
  const rt = new THREE.WebGLRenderTarget(4, 4, { samples: 4, type: THREE.HalfFloatType }); rt.depthTexture = new THREE.DepthTexture(4, 4); rt.depthTexture.type = THREE.UnsignedIntType;
  const u = { t: { value: rt.texture }, d: { value: rt.depthTexture }, near: { value: 0.1 }, far: { value: 1200 }, focus: { value: 5 }, amount: { value: 1 }, vig: { value: 0.28 }, asp: { value: 9 / 16 } };
  const m = new THREE.ShaderMaterial({ uniforms: u, depthTest: false, depthWrite: false, vertexShader: "varying vec2 v; void main(){ v=uv; gl_Position=vec4(position.xy,0.,1.); }", fragmentShader: `
    varying vec2 v; uniform sampler2D t,d; uniform float near,far,focus,amount,vig,asp;
    float z(vec2 p){ float n=texture2D(d,p).x*2.-1.; return 2.*near*far/(far+near-n*(far-near)); }
    // blur radius in screen heights: nothing within 14 % of the focus distance, then growing with 1/z like a real lens
    float coc(float q){ float c=abs(1.-focus/q); return clamp((c-.14)*.0165*amount,0.,.0125); }
    void main(){ vec2 k[${N}]; ${TAPS.map((x, i) => `k[${i}]=${x};`).join("")}
      float zc=z(v),c=coc(zc); vec3 s=texture2D(t,v).rgb; float w=1.;
      for(int i=0;i<${N};i++){ vec2 o=k[i]*.0125; vec2 p=v+vec2(o.x/asp,o.y); float r=length(o),zp=z(p),cp=coc(zp); float a=zp>zc?min(cp,c):cp; float g=smoothstep(r-.0012,r+.0004,a); s+=texture2D(t,p).rgb*g; w+=g; }
      s/=w; vec2 e=v-.5; s*=1.-vig*smoothstep(.25,.85,length(e)*1.25); gl_FragColor=vec4(s,1.);
      #include <colorspace_fragment>
    }` });
  const q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), m); q.frustumCulled = false; const sc = new THREE.Scene(); sc.add(q); const oc = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1), sz = new THREE.Vector2();
  return (gl: THREE.WebGLRenderer, scene: THREE.Scene, cam: THREE.PerspectiveCamera) => {
    gl.getDrawingBufferSize(sz); if (rt.width !== sz.x || rt.height !== sz.y) rt.setSize(sz.x, sz.y);
    u.near.value = cam.near; u.far.value = cam.far; u.focus.value = cam.userData.focus ?? 6; u.amount.value = cam.userData.blur ?? 1; u.asp.value = sz.x / sz.y;
    gl.setRenderTarget(rt); gl.render(scene, cam); gl.setRenderTarget(null); gl.render(sc, oc);
  };
}
