// drawPlane(g, x, y, size, yaw, elev, strobe): size = span in px; yaw 0 = flying straight away, 90 = left to right
function planeModel(){
  const F=[]; const tri=(a,b,c,col)=>F.push({v:[a,b,c],col});
  const quad=(a,b,c,d,col)=>{tri(a,b,c,col);tri(a,c,d,col)};
  const body=[198,238,184], wing=[186,230,172], dark=[120,165,112];
  function tube(cx,sec,n,col){ for(let i=0;i<sec.length-1;i++){const [z0,r0,y0]=sec[i],[z1,r1,y1]=sec[i+1];
    for(let j=0;j<n;j++){const a=j/n*2*Math.PI,b=(j+1)/n*2*Math.PI, P=(z,r,y,t)=>[cx+Math.cos(t)*r, y+Math.sin(t)*r, z];
      quad(P(z0,r0,y0,a),P(z0,r0,y0,b),P(z1,r1,y1,b),P(z1,r1,y1,a),col);}}}
  tube(0,[[50,0.3,-0.5],[47,3,-0.3],[41,4.8,0],[20,5.2,0],[0,5.2,0],[-20,5,0],[-34,3.6,1],[-44,2,2],[-50,0.4,2.6]],14,body);
  for(const s of [-1,1]){
    quad([s*4,-1.5,14],[s*50,3,-17],[s*50,3,-22],[s*4,-1.5,-7],wing);          // wing
    quad([s*2,1,-35],[s*20,2.5,-49],[s*20,2.5,-53],[s*2,1,-46],wing);          // tailplane
    for(const [x,z,y] of [[17,11,-3.8],[30,2,-2.8]]) tube(s*x,[[z+6,1.9,y],[z+5,2.6,y],[z-3,2.3,y],[z-6,1.2,y]],10,dark);
  }
  quad([0,4,-32],[0,21,-48],[0,21,-54],[0,3,-46],body);                        // fin
  return F;
}
const PLANE=planeModel();
function drawPlane(g,X,Y,size,yaw,elev,strobe){
  const k=size/100, c=Math.cos(yaw), s=Math.sin(yaw), ce=Math.cos(elev), se=Math.sin(elev), D=420;
  const P=([x,y,z])=>{ const wx=x*c+z*s, wz=-x*s+z*c, sy=y*ce+wz*se, d=wz*ce-y*se, f=D/(D+d); return [X+wx*f*k, Y-sy*f*k, d, [wx,y,wz]]; };
  const faces=PLANE.map(f=>{ const p=f.v.map(P), [a,b,cc]=p.map(q=>q[3]);
    const u=[b[0]-a[0],b[1]-a[1],b[2]-a[2]], v=[cc[0]-a[0],cc[1]-a[1],cc[2]-a[2]];
    let n=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]]; const l=Math.hypot(...n)||1;
    const lit=0.62+0.38*Math.abs((n[0]*-0.3+n[1]*0.85+n[2]*-0.43)/l);
    return {p, d:(p[0][2]+p[1][2]+p[2][2])/3, col:`rgb(${f.col.map(q=>Math.round(q*lit)).join(',')})`}; }).sort((a,b)=>b.d-a.d);
  const path=f=>{ g.beginPath(); g.moveTo(f.p[0][0],f.p[0][1]); g.lineTo(f.p[1][0],f.p[1][1]); g.lineTo(f.p[2][0],f.p[2][1]); g.closePath(); };
  g.lineJoin='round'; g.strokeStyle='#14200f'; g.lineWidth=Math.max(1,2.4*k);
  for(const f of faces){ path(f); g.stroke(); }                                 // outline round the whole shape
  g.lineWidth=Math.max(0.4,0.3*k);
  for(const f of faces){ path(f); g.fillStyle=f.col; g.strokeStyle=f.col; g.fill(); g.stroke(); }
  const lamp=(pt,col,r)=>{ const [x,y]=P(pt), R=Math.max(1,r*k), gr=g.createRadialGradient(x,y,0,x,y,R*3);
    gr.addColorStop(0,`rgba(${col},0.85)`); gr.addColorStop(1,`rgba(${col},0)`); g.fillStyle=gr; g.beginPath(); g.arc(x,y,R*3,0,7); g.fill();
    g.fillStyle=`rgb(${col})`; g.beginPath(); g.arc(x,y,R,0,7); g.fill(); };
  lamp([-50,3,-19.5],'255,40,30',1.3); lamp([50,3,-19.5],'40,255,90',1.3); if(strobe) lamp([0,2.6,-50],'255,255,255',1.6);
}
