// A save is a Uint8Array of 0x7FC numbers, front to back as the game writes it.
const LEN=0x7FC, WIDE=0x3C0, T0=26.78, PER=0.00257, FR=1000/60.0988;
const apply=(txt,base)=>{const d=new Uint8Array(LEN);if(base)d.set(base);if(txt)for(const r of txt.split(',')){const k=r.indexOf(':');let a=parseInt(r.slice(0,k),16);for(let i=k+1;i<r.length;i+=2)d[a++]=parseInt(r.substr(i,2),16)}return d};
const w16=(d,a,v)=>{if(v!==undefined){d[a]=v&255;d[a+1]=v>>8&255}return d[a]|d[a+1]<<8};
const total=d=>{let s=0;for(let i=0;i<WIDE;i++)s+=d[i];return s};
const bs=c=>(c&255)+(c>>8);
// Stopping points c (first c numbers new, the rest old) whose total equals the old save's total.
function runs(N,O,lim=LEN-1){
  let first=-1,last=-1;for(let i=0;i<LEN;i++)if(N[i]!==O[i]){if(first<0)first=i;last=i}
  const r=[];let D=0;if(first<0)return r;
  for(let c=1;c<=lim;c++){D+=N[c-1]-O[c-1];if(D%65536===0&&c>first&&c<=last){const p=r[r.length-1];if(p&&p[1]===c-1)p[1]=c;else r.push([c,c])}}
  return r}
const GEAR=[0x64,30],ITEM=[0x82,30],KEYS=[0xA0,15],TRASH=0xA0;
const bag=(d,[a,n])=>Array.from(d.subarray(a,a+n)).filter(x=>x!==255);
const add=(d,[a,n],id)=>{for(let i=a;i<a+n;i++)if(d[i]===255){d[i]=id;return true}return false};
const drop=(d,[a,n],id)=>{for(let i=a+n-1;i>=a;i--)if(d[i]===id){d[i]=255;return true}return false};
// Trades that move the save's total by exactly `need`.
function trades(d,need,shop,max=5){
  const I=DATA.items,c0=w16(d,0xAF),own={},ops=[],inShop=new Set(DATA.shops.flatMap(s=>s[1]));
  for(const x of bag(d,GEAR).concat(bag(d,ITEM)))if(x!==TRASH&&I[x])own[x]=(own[x]||0)+1;
  const fg=30-bag(d,GEAR).length,fi=30-bag(d,ITEM).length;
  for(const i of shop){const p=I[i][2];ops.push(['buy',i,i-255,-p,1,1]);ops.push(['loop',i,0,(p>>1)-p,2,1.4])}
  for(const k in own){const i=+k,p=I[i][2],odd=inShop.has(i)?0:4;
    if(shop.length&&p>0&&p<9999)ops.push(['sell',i,255-i,p>>1,1,1+odd]);
    if(I[i][3]==='i')ops.push(['throw',i,255-i,0,1,1.2+odd])}
  const n=ops.length,one=[[]],two=[],three=[];
  for(let a=0;a<n;a++){one.push([a]);for(let b=a;b<n;b++){two.push([a,b]);for(let c=b;c<n;c++)three.push([a,b,c])}}
  const out=[],seen=new Set();
  const check=(set,bulk,k)=>{
    let di=0,dc=0;if(bulk>=0){di=ops[bulk][2]*k;dc=ops[bulk][3]*k}
    for(const q of set){let a=di,b=dc;for(const o of q){a+=ops[o][2];b+=ops[o][3]}
      const c=c0+b;if(c<0||c>999||a+bs(c)-bs(c0)!==need)continue;
      const m=new Map();if(bulk>=0)m.set(bulk,k);for(const o of q)m.set(o,(m.get(o)||0)+1);
      const s=plan(m);if(s){const key=s.steps.map(x=>x.op+x.id+'x'+x.n).sort().join();if(!seen.has(key)){seen.add(key);out.push(s)}}}};
  const plan=m=>{
    const L=[...m].map(([o,k])=>({op:ops[o][0],id:ops[o][1],n:k,cost:ops[o][3],s:ops[o][5]*k}));
    const use={},way={};let g=0,it=0;
    for(const x of L){way[x.id]=(way[x.id]||'')+(x.op==='buy'?'b':x.op==='loop'?'l':'s');
      if(x.op==='sell'||x.op==='throw')use[x.id]=(use[x.id]||0)+x.n;
      if(x.op==='buy')I[x.id][3]==='g'?g+=x.n:it+=x.n}
    for(const i in use)if(use[i]>own[i])return null;
    for(const i in way)if(way[i].includes('b')&&way[i].includes('s'))return null;
    const go=ord=>{let c=c0,G=fg,T=fi;const st=[...L].sort((a,b)=>ord.indexOf(a.op)-ord.indexOf(b.op));
      for(const x of st){const p=I[x.id][2],r=I[x.id][3]==='g';
        if(x.op==='loop'){if((r?G:T)<1||c+x.cost*(x.n-1)<p)return null;c+=x.cost*x.n}
        else if(x.op==='buy'){c-=p*x.n;r?G-=x.n:T-=x.n;if(c<0||G<0||T<0)return null}
        else{if(x.op==='sell')c+=(p>>1)*x.n;r?G+=x.n:T+=x.n;if(c>999)return null}
        x.after=c}
      return st.map(({op,id,n,after})=>({op,id,n,after}))};
    const st=go(['buy','loop','sell','throw'])||go(['throw','sell','loop','buy']);
    if(!st)return null;
    return{steps:st,coins:st.length?st[st.length-1].after:c0,score:L.reduce((a,x)=>a+x.s,0)+L.length*.7}};
  const bulk=set=>{ops.forEach((o,i)=>{if(o[0]==='loop')return;const top=o[0]==='buy'?(I[o[1]][3]==='g'?fg:fi)+4:own[o[1]];for(let k=2;k<=top;k++)check(set,i,k)})};
  check(one,-1,0);check(two,-1,0);
  if(out.length<max&&n<70)check(three,-1,0);
  if(out.length<max)bulk(one.concat(two));
  if(!out.length&&n<45)bulk(three);
  return out.sort((a,b)=>a.score-b.score).slice(0,max)}
// Coin counts that would move the total by `need` with nothing else changed, nearest first.
const coinFix=(d,need)=>{const c0=w16(d,0xAF),r=[];for(let c=0;c<1000;c++)if(c!==c0&&bs(c)-bs(c0)===need)r.push(c);return r.sort((a,b)=>Math.abs(a-c0)-Math.abs(b-c0))};
// Letters: number in the save -> [sign, kana page, line, place]
const LET=(()=>{const m=new Map(),H=DATA.letH,K=DATA.letK;DATA.let.forEach((r,y)=>r.forEach((v,x)=>{if(v===32)return;const h=[...H[y]][x],k=[...K[y]][x];if(v>=0x5E){m.set(v,[h,'ひらがな',y+1,x+1]);m.set(v+1,[k,'カタカナ',y+1,x+1])}else m.set(v,[h,'ひらがな',y+1,x+1])}));return m})();
const CODE=new Map([...LET].map(([k,v])=>[v[0],k]));
const nameOf=d=>Array.from(d.subarray(0xB5,0xBD)).map(x=>x===32?'':(LET.get(x)||['?'])[0]).join('');
const setName=(d,t)=>{const c=[...t.normalize('NFC')].map(x=>CODE.get(x));if(c.length>8||c.includes(undefined))return false;for(let i=0;i<8;i++)d[0xB5+i]=c[i]===undefined?32:c[i];return true};
function nameFix(d,need){
  const c=Array.from(d.subarray(0xB5,0xBD)),n=c.findIndex(x=>x===32),len=n<0?8:n,A=[...LET.keys()].filter(k=>CODE.get(LET.get(k)[0])===k).sort((a,b)=>a-b),has=new Set(A),out=[];
  const put=ch=>{const q=c.slice();for(const [i,v] of ch)q[i]=v;out.push(q)};
  const P=[];for(let i=Math.min(len,7);i>=0;i--)P.push(i);
  for(const i of P)if(has.has(c[i]+need))put([[i,c[i]+need]]);
  if(!out.length)for(let a=len-1;a>0&&!out.length;a--)for(const v of A){const r=need-(v-c[a]);if(has.has(c[a-1]+r)){put([[a,v],[a-1,c[a-1]+r]]);break}}
  if(!out.length&&len<7)for(const v of A){const r=need-(v-32);if(has.has(32+r)){put([[len,v],[len+1,32+r]]);break}}
  if(!out.length){const q=c.slice(0,len);let r=need;for(let i=0;i<8&&r;i++){const o=q[i]===undefined?32:q[i];const best=A.reduce((m,v)=>Math.abs(o+r-v)<Math.abs(o+r-m)?v:m,A[0]);q[i]=best;r-=best-o}if(!r)out.push([...q,...Array(8-q.length).fill(32)])}
  return out.slice(0,2)}
const tms=c=>T0+c*PER;
const erf=x=>{const t=1/(1+.3275911*Math.abs(x)),y=1-(((((1.061405429*t-1.453152027)*t)+1.421413741)*t-.284496736)*t+.254829592)*t*Math.exp(-x*x);return x<0?-y:y};
// Chance of a hit: the pad is read once per frame, so the A press lands anywhere in a frame; sd = how unsteady the hand is.
function odds(a,b,sd,aim){let p=0;const phi=x=>.5*(1+erf(x/sd/Math.SQRT2));for(let i=0;i<64;i++){const u=FR*(i+.5)/64;p+=phi(b+u-aim)-phi(a+u-aim)}return p/64}
