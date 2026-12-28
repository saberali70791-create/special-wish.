"""New Year 2027 wishes. Run: python newyear_wish.py  (no libraries to install)."""
import json
import webbrowser
from pathlib import Path

MY_NAME = "Saber"

# effect: fireworks / sakura / galaxy / lanterns
FRIENDS = [
    {"name": "yasir ali", "gift": "trophy", "note": "A golden trophy for the best friend ever", "role": "Best friend", "effect": "fireworks", "color": "#ffb347",
     "quote": "You are the one commit I would never revert. Here's to another year of chaos together."},
    {"name": "Aidah Khan", "gift": "dreamjar", "note": "A jar of stars, one for every dream you carry", "role": "My sister and best friend", "effect": "sakura", "color": "#ff7eb6",
     "quote": "You are the sister my heart chose and the best friend I got lucky with. Dream as big as you like. I will be right here, cheering the loudest."},
    {"name": "syeda zehra", "gift": "rocket", "note": "A rocket to carry your big dreams", "role": "The big dreamer", "effect": "galaxy", "color": "#6ee7ff",
     "quote": "Your dreams were never too big. May this year finally be big enough for them."},
    {"name": "Irshad hussain", "gift": "rose", "note": "A rose that will never fade", "role": "The bright light", "effect": "lanterns", "color": "#c59bff",
     "quote": "You light up every room. May that light find its way back to you all year."},
    {"name": "Abrar", "gift": "gamepad", "note": "A controller, because every great game needs a player two", "role": "My brother from another mother", "effect": "fireworks", "color": "#5dffb0",
     "quote": "Best friends like you don't come with a restart button, so I'm keeping you for life. Here's to more wins, more laughs and zero game overs."},
]

HTML = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>A secret for you</title>
<style>
@import url('https://fonts.googleapis.com/css2?family=Dancing+Script:wght@700&family=Outfit:wght@300;600;800&display=swap');
*{margin:0;padding:0;box-sizing:border-box}
body{overflow:hidden;background:#090620;color:#fff;font-family:Outfit,sans-serif;text-align:center}
canvas{position:fixed;inset:0}
main{position:relative;height:100vh;height:100dvh;overflow:auto;display:grid;place-items:safe center;padding:20px}
.hello{font:700 clamp(2rem,7vw,3.6rem) 'Dancing Script',cursive;text-shadow:0 0 20px #ff8fd0}
.title{font-size:clamp(3rem,13vw,7.5rem);font-weight:800;line-height:1;background:linear-gradient(100deg,#fff 20%,#ffd36e 35%,#ff7eb6 50%,#8be9ff 65%,#fff 80%);background-size:250%;-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 0 28px #ff7eb699);animation:shine 5s linear infinite}
@keyframes shine{to{background-position:-250%}}
#grid{display:flex;flex-wrap:wrap;justify-content:center;gap:16px;margin-top:28px;max-width:820px}
.f{width:160px;padding:20px 10px;border-radius:24px;border:1px solid #ffffff40;background:linear-gradient(160deg,#ffffff24,#ffffff08);backdrop-filter:blur(10px);color:#fff;font:600 1.3rem Outfit,sans-serif;cursor:pointer;transition:transform .15s,box-shadow .3s;animation:rise .8s backwards}
.f i{display:grid;place-items:center;width:64px;height:64px;margin:0 auto 10px;border-radius:50%;font-style:normal;font-size:1.8rem;background:var(--c);box-shadow:0 0 30px var(--c)}
.f:hover,.f:focus-visible{box-shadow:0 0 45px var(--c);border-color:var(--c)}
@keyframes rise{from{opacity:0;translate:0 60px}}
#card{display:none;max-width:640px;padding:36px 26px;border-radius:32px;background:#0b082699;border:1px solid var(--c);box-shadow:0 0 70px var(--c),inset 0 0 40px #ffffff12;backdrop-filter:blur(8px)}
#card.on{display:block;animation:flip 1.1s cubic-bezier(.2,1.3,.3,1)}
@keyframes flip{from{opacity:0;transform:perspective(900px) rotateY(100deg) scale(.4)}}
#who{font:700 clamp(3rem,12vw,5.5rem) 'Dancing Script',cursive;color:var(--c);text-shadow:0 0 30px var(--c)}
#quote{font-weight:300;font-size:1.35rem;line-height:1.7;min-height:7em;margin:16px 0}
#back{margin-top:20px;padding:11px 28px;border:0;border-radius:40px;background:var(--c);color:#120a26;font:600 1rem Outfit,sans-serif;cursor:pointer}
#wipe{position:fixed;inset:0;pointer-events:none;clip-path:circle(0 at 50% 50%)}
#lock{display:none;font-size:1.4rem}
#hold{--p:0%;width:190px;height:190px;margin:28px;border-radius:50%;border:0;color:#fff;font:800 1.8rem Outfit,sans-serif;cursor:pointer;touch-action:none;user-select:none;-webkit-user-select:none;-webkit-touch-callout:none;background:radial-gradient(#190f3a 58%,transparent 60%),conic-gradient(var(--c) var(--p),#ffffff22 0);box-shadow:0 0 50px var(--c)}
.title{font-family:'Dancing Script',cursive}
.by{margin-top:34px;font:700 1.5rem 'Dancing Script',cursive;opacity:.85}
body::after{content:"";position:fixed;inset:0;pointer-events:none;background:radial-gradient(transparent 55%,#000b)}
#gift{display:none}
#stage{position:relative;width:280px;height:340px;margin:auto}
#box{position:absolute;bottom:0;left:50px;width:180px;height:170px;border:0;background:none;cursor:pointer;animation:float 2s ease-in-out infinite alternate}
@keyframes float{to{translate:0 -14px;filter:drop-shadow(0 30px 30px var(--c))}}
.base,.lid{position:absolute;left:0;bottom:0;width:180px;height:125px;border-radius:8px 8px 18px 18px;background:linear-gradient(90deg,transparent 42%,#ffe28a 42% 50%,#b8860b 58%,transparent 58%),linear-gradient(105deg,var(--c),#2a1250);box-shadow:inset 0 14px 20px #0006}
.lid{left:-10px;bottom:118px;width:200px;height:40px;z-index:1;border-radius:8px;box-shadow:0 8px 12px #0007;transition:1s cubic-bezier(.2,.8,.3,1)}
.lid::after{content:"🎀";position:absolute;left:70px;top:-38px;font-size:48px}
#item{position:absolute;left:30px;bottom:50px;width:220px;opacity:0;scale:.2;transition:1.2s .3s cubic-bezier(.2,1.4,.3,1);filter:drop-shadow(0 0 25px var(--c))}
.open #item{opacity:1;scale:1;bottom:120px}
.open .lid{translate:120px -220px;rotate:50deg;opacity:0}
#note{font-size:1.3rem;margin:18px}
#next{visibility:hidden;padding:12px 30px;border:0;border-radius:40px;background:var(--c);color:#120a26;font:600 1rem Outfit,sans-serif;cursor:pointer}
</style></head><body>
<canvas id="c"></canvas>
<main>
 <section id="home"><div class="title">For you</div><p>Tap your name</p><div id="grid"></div><p class="by">Made by Saber, just for you</p></section>
 <section id="lock"><p id="ask"></p><button id="hold">HOLD</button><p id="tip">Press and hold. Do not let go.</p></section>
 <section id="gift"><div id="stage"><div id="item"></div><button id="box" aria-label="Open your gift"><span class="lid"></span><span class="base"></span></button></div><p id="note">Tap your gift</p><button id="next">Read your wish</button></section>
 <section id="card"><p id="role"></p><h1 id="who"></h1><p class="hello">Happy New Year!</p><p id="quote"></p><p id="from"></p><button id="back">Back to friends</button></section>
</main>
<div id="wipe"></div>
<script>
const FRIENDS=__DATA__, ME=__ME__;
const $=id=>document.getElementById(id), c=$('c'), x=c.getContext('2d'), R=(a,b)=>a+Math.random()*(b-a);
let W,H,effect='home',P=[],S=[],t=0,mx=0,typing;
function size(){const d=devicePixelRatio||1;W=innerWidth;H=innerHeight;c.width=W*d;c.height=H*d;c.style.width=W+'px';c.style.height=H+'px';x.setTransform(d,0,0,d,0,0);
 S=Array.from({length:300},()=>({x:R(0,W),y:R(0,H*.8),r:R(.4,1.8),p:R(0,7)}));}
addEventListener('resize',size);size();
addEventListener('pointermove',e=>mx=e.clientX/W-.5);
addEventListener('pointerdown',e=>{if(effect!=='home'&&effect!=='reveal')burst(e.clientX,e.clientY)});

function dot(px,py,r,col){x.fillStyle=col;x.beginPath();x.arc(px,py,Math.max(r,0),0,7);x.fill();}
function burst(px,py){const h=R(0,360);for(let i=0;i<110;i++){const a=R(0,6.283),s=i%3?R(3,6):R(1,3);P.push({k:'f',x:px,y:py,vx:Math.cos(a)*s,vy:Math.sin(a)*s,life:1,h:h+R(-25,25)});}}

function aurora(){x.save();x.globalCompositeOperation='lighter';
 ['#1de9b622','#7c4dff2b','#ff408120'].forEach((col,k)=>{x.strokeStyle=col;x.lineWidth=3;
  for(let i=0;i<W;i+=7){const y=H*(.22+k*.08)+Math.sin(i*.006+t*.012+k*2)*55;x.beginPath();x.moveTo(i,y);x.lineTo(i,y+70+Math.sin(i*.03+t*.03)*45);x.stroke();}});x.restore();}
function moon(){const r=Math.min(W,H)*.13,px=W*.8-mx*20,py=H*.2;x.save();x.shadowColor='#ffd9a0';x.shadowBlur=90;dot(px,py,r,'#fff1d6');x.shadowBlur=0;
 [[-.3,-.2,.18],[.25,.2,.25],[.3,-.4,.1]].forEach(([a,b,s])=>dot(px+a*r,py+b*r,s*r,'#ecd3b4'));x.restore();}
function ridge(base,amp,col,k,depth){x.fillStyle=col;x.beginPath();x.moveTo(0,H);for(let i=0;i<=W+10;i+=10){const u=(i+mx*depth)*k;x.lineTo(i,H*base+Math.sin(u)*amp+Math.sin(u*2.7)*amp*.4);}x.lineTo(W,H);x.fill();}
function city(){for(let i=0;i<W/34+2;i++){const bx=i*34-mx*40-20,h=40+(i*67%90);x.fillStyle='#150d35';x.fillRect(bx,H*.86-h,28,H);
 x.fillStyle='#ffd77a';for(let j=8;j<h;j+=14)if((i*7+j)%5<2)x.fillRect(bx+6+(j%3)*6,H*.86-h+j,4,5);}}
// two friends sitting on the hill, watching the sky
function friends(){const px=W*.18,py=H*.9;x.fillStyle='#05030f';
 [[0,1],[46,.9]].forEach(([o,s])=>{dot(px+o,py-48*s,13*s,'#05030f');x.beginPath();x.moveTo(px+o-20*s,py+20);x.quadraticCurveTo(px+o-12*s,py-42*s,px+o,py-36*s);x.quadraticCurveTo(px+o+18*s,py-30*s,px+o+22*s,py+20);x.fill();});}

function spawn(){
 if(effect==='fireworks'&&Math.random()<.05)burst(R(W*.1,W*.9),R(H*.1,H*.45));
 if(effect==='sakura'&&P.length<220)for(let i=0;i<2;i++)P.push({k:'p',x:R(-200,W),y:-20,vx:R(1,2.5),vy:R(.8,2),s:R(5,13),p:R(0,7),life:1});
 if(effect==='lanterns'&&Math.random()<.14)P.push({k:'l',x:R(0,W),y:H+50,vy:-R(.5,1.6),s:R(9,28),p:R(0,7),life:1});
 if(effect==='galaxy'){for(let i=0;i<6;i++)P.push({k:'g',a:(i%3)*2.094+t*.02+R(-.25,.25),d:R(5,25),h:R(180,310),life:1});
  if(Math.random()<.04)P.push({k:'m',x:R(W*.3,W*1.2),y:R(0,H*.3),life:1});}
}
function draw(p){
 if(p.k==='t'){p.x+=(p.tx-p.x)*.08;p.y+=(p.ty-p.y)*.08;dot(p.x+R(-1,1),p.y+R(-1,1),2.2,`hsl(${p.h} 100% 72%)`);}
 else if(p.k==='f'){const ox=p.x,oy=p.y;p.x+=p.vx;p.y+=p.vy;p.vx*=.965;p.vy=p.vy*.965+.05;p.life-=.012;
  x.strokeStyle=`hsla(${p.h},100%,70%,${p.life})`;x.lineWidth=2.5;x.beginPath();x.moveTo(ox-p.vx*3,oy-p.vy*3);x.lineTo(p.x,p.y);x.stroke();}
 else if(p.k==='p'){p.x+=p.vx+Math.sin(t*.03+p.p);p.y+=p.vy;x.save();x.translate(p.x,p.y);x.rotate(t*.02+p.p);x.scale(1,Math.abs(Math.sin(t*.04+p.p))+.2);
  x.fillStyle='#ffbfdc';x.beginPath();x.moveTo(0,-p.s);x.quadraticCurveTo(p.s,0,0,p.s);x.quadraticCurveTo(-p.s,0,0,-p.s);x.fill();x.restore();if(p.y>H+20)p.life=0;}
 else if(p.k==='l'){p.y+=p.vy;p.x+=Math.sin(t*.02+p.p)*.5;dot(p.x+p.s/2,p.y+p.s*.7,p.s*1.8,'#ff9a3c18');x.fillStyle='#ffad55';x.beginPath();x.roundRect(p.x,p.y,p.s,p.s*1.35,p.s*.4);x.fill();
  dot(p.x+p.s/2,p.y+p.s,p.s*.22,'#fff6bd');if(p.y<-60)p.life=0;}
 else if(p.k==='g'){p.a+=.01;p.d+=1.5;p.life-=.004;dot(W/2+Math.cos(p.a+p.d*.008)*p.d,H/2+Math.sin(p.a+p.d*.008)*p.d*.55,1.7,`hsla(${p.h},100%,72%,${p.life})`);}
 else{p.x-=14;p.y+=7;p.life-=.02;x.strokeStyle=`rgba(255,255,255,${p.life})`;x.lineWidth=2;x.beginPath();x.moveTo(p.x,p.y);x.lineTo(p.x+120,p.y-60);x.stroke();}
}
function loop(){
 t++;const g=x.createLinearGradient(0,0,0,H);g.addColorStop(0,'#080523');g.addColorStop(.55,'#3b1d6e');g.addColorStop(.85,'#e0608f');g.addColorStop(1,'#ffb37a');x.fillStyle=g;x.fillRect(0,0,W,H);
 for(const s of S){x.globalAlpha=.5+.5*Math.sin(t*.03+s.p);x.fillStyle='#fff';x.fillRect(s.x-mx*8,s.y,s.r,s.r);}x.globalAlpha=1;
 aurora();moon();ridge(.72,50,'#4b2673',.006,30);ridge(.79,35,'#2c1755',.01,60);city();
 spawn();x.save();x.globalCompositeOperation='lighter';P.filter(p=>p.k!=='p').forEach(draw);x.restore();P.filter(p=>p.k==='p').forEach(draw);
 P=P.filter(p=>p.life>0);ridge(.91,14,'#05030f',.008,0);friends();requestAnimationFrame(loop);
}
function wipe(col,then){const w=$('wipe');w.style.background=col;
 w.animate([{clipPath:'circle(0 at 50% 50%)',opacity:1},{clipPath:'circle(100% at 50% 50%)',opacity:1,offset:.5},{clipPath:'circle(100% at 50% 50%)',opacity:0}],900);setTimeout(then,420);}
// each gift is drawn as shaded SVG
const ball=(x,y,r,f='url(#g)')=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${f}"/>`;
const art=(a,b,body)=>`<svg viewBox="0 0 200 200"><defs><radialGradient id="g" cx=".35" cy=".3" r=".8"><stop stop-color="${a}"/><stop offset="1" stop-color="${b}"/></radialGradient></defs>${body}</svg>`;
const GIFTS={
 teddy:art('#e8b07a','#7a4520',ball(58,45,24)+ball(142,45,24)+ball(58,45,11,'#f3cfa8')+ball(142,45,11,'#f3cfa8')+ball(100,145,52)+ball(48,130,22)+ball(152,130,22)+ball(65,180,22)+ball(135,180,22)+ball(100,76,50)+ball(100,95,22,'#f6dcc0')+ball(80,68,6,'#1b0d05')+ball(120,68,6,'#1b0d05')+ball(100,87,8,'#1b0d05')+'<path d="M100 122l-28-13v28zm0 0l28-13v28z" fill="#e63963"/>'),
 rose:art('#ff6b81','#7a0022','<path d="M100 95Q92 145 104 195" stroke="#2f8f4e" stroke-width="7" fill="none"/><path d="M101 150q45-35 55-5q-25 30-55 5M99 170q-45-30-52 0q25 25 52 0" fill="#3fae62"/>'+ball(100,70,48)+'<path d="M62 65q35 50 78 0M75 52q25 35 52 2M88 48q12 20 28 3q-8-20-28-3" fill="none" stroke="#ffb3c0" stroke-width="3"/>'),
 trophy:art('#fff3b0','#b07a08','<path d="M55 30h90v35q0 50-45 55q-45-5-45-55z M90 115h20v40H90z M62 155h76v28H62z" fill="url(#g)"/><path d="M55 45H30q0 45 38 48M145 45h25q0 45-38 48" stroke="#d9a520" stroke-width="9" fill="none"/><text x="100" y="82" font-size="42" text-anchor="middle" fill="#8a5a00">★</text>'),
 dreamjar:art('#e8f7ff','#6aa8d8','<rect x="70" y="18" width="60" height="24" rx="6" fill="#c8924f"/><rect x="45" y="40" width="110" height="150" rx="34" fill="url(#g)" fill-opacity=".35" stroke="#dff3ff" stroke-width="4"/>'+[[80,160,34],[122,165,28],[100,128,44],[75,100,24],[128,108,30],[104,72,26]].map(([x,y,z])=>`<text x="${x}" y="${y}" font-size="${z}" text-anchor="middle" fill="#ffe066">★</text>`).join('')+'<path d="M62 65q-8 45 0 95" stroke="#fff" stroke-width="6" fill="none" opacity=".6"/>'),
 gamepad:art('#7df5c0','#12654f','<path d="M55 65h90q35 0 45 70q8 45-20 45q-18 0-38-35H68q-20 35-38 35q-28 0-20-45q10-70 45-70z" fill="url(#g)"/><path d="M52 92h14v14h14v14H66v14H52v-14H38v-14h14z" fill="#0c2e27"/>'+ball(145,95,9,'#ffd447')+ball(164,113,9,'#ff5d7a')+ball(126,113,9,'#5db8ff')+ball(145,131,9,'#ffffff')),
 rocket:art('#ffffff','#7f93b8','<path d="M80 150q20 60 20 45q0 15 20-45z" fill="#ffad33"/><path d="M100 10q55 50 28 145H72Q45 60 100 10z" fill="url(#g)"/><path d="M73 110l-35 55l38-12zM127 110l35 55l-38-12zM100 10q22 20 28 42H72q6-22 28-42" fill="#e8455f"/>'+ball(100,82,20,'#1d3f78')+ball(94,76,7,'#9fe8ff'))};
let friend,held=0,raf,busy=false;
function show(f){friend=f;effect='home';$('home').style.display='none';$('lock').style.display='block';
 $('lock').style.setProperty('--c',f.color);$('ask').textContent=f.name+', are you sure you are ready?';}
function charge(){if(busy||raf)return;const start=performance.now();
 (function step(now){held=Math.min((now-start)/2500,1);$('hold').style.setProperty('--p',held*100+'%');
  c.style.translate=`${R(-9,9)*held}px ${R(-9,9)*held}px`;$('hold').textContent=held<.34?'3':held<.67?'2':'1';
  if(held<1)raf=requestAnimationFrame(step);else boom();})(start);}
function release(){if(busy)return;cancelAnimationFrame(raf);raf=0;c.style.translate='';$('hold').textContent='HOLD';$('hold').style.setProperty('--p','0%');}
function boom(){busy=true;raf=0;c.style.translate='';const f=friend;
 wipe('#fff',()=>{$('lock').style.display='none';$('gift').style.display='block';$('gift').style.setProperty('--c',f.color);
  $('item').innerHTML=GIFTS[f.gift]||GIFTS.teddy;burst(W/2,H*.3);});}
$('box').onclick=()=>{if($('stage').className)return;$('stage').className='open';$('note').textContent=friend.note;
 for(let i=0;i<5;i++)setTimeout(()=>burst(R(W*.15,W*.85),R(H*.1,H*.5)),i*300);$('next').style.visibility='visible';};
$('next').onclick=()=>(AC=AC||new (window.AudioContext||window.webkitAudioContext)(),AC.resume(),0)||wipe(friend.color,()=>{$('gift').style.display='none';card(friend);});
// sounds are made by the browser, so no audio files are needed
let AC;
function note(freq,when,len,vol){const o=AC.createOscillator(),g=AC.createGain(),t0=AC.currentTime+when;o.type='sine';o.frequency.value=freq;
 g.gain.setValueAtTime(0,t0);g.gain.linearRampToValueAtTime(vol,t0+.02);g.gain.exponentialRampToValueAtTime(.001,t0+len);o.connect(g);g.connect(AC.destination);o.start(t0);o.stop(t0+len);}
function chime(){if(!AC)return;AC.resume();
 [523,659,784,1047,880,1047,1319].forEach((n,i)=>{note(n,i*.18,1.4,.18);note(n*2,i*.18,.6,.05);});
 [262,330,392,523].forEach(n=>note(n,1.35,3,.09));
 for(let i=0;i<14;i++)note(R(2000,4200),1.6+i*.11,.25,.03);}
function card(f){chime();effect=f.effect;$('card').style.setProperty('--c',f.color);$('card').className='on';
 $('role').textContent=f.role;$('who').textContent=f.name;$('from').textContent='Made for you by '+ME;
 let i=0;clearInterval(typing);$('quote').textContent='';typing=setInterval(()=>{$('quote').textContent=f.quote.slice(0,++i);if(i>=f.quote.length)clearInterval(typing)},40);}
const h=$('hold');h.onpointerdown=charge;h.onpointerup=h.onpointerleave=h.onpointercancel=release;h.oncontextmenu=e=>e.preventDefault();
h.onkeydown=e=>{if(e.key===' '||e.key==='Enter'){e.preventDefault();charge();}};h.onkeyup=release;
FRIENDS.forEach((f,i)=>{const b=document.createElement('button');b.className='f';b.style.setProperty('--c',f.color);b.style.animationDelay=i*.15+'s';
 const a=document.createElement('i');a.textContent=f.name[0];b.append(a,f.name);b.onclick=()=>show(f);
 b.onpointermove=e=>{const r=b.getBoundingClientRect();b.style.transform=`perspective(500px) rotateY(${(e.clientX-r.left-r.width/2)/4}deg) rotateX(${(r.height/2+r.top-e.clientY)/5}deg) scale(1.08)`;};
 b.onpointerleave=()=>b.style.transform='';$('grid').appendChild(b);});
$('back').onclick=()=>wipe('#fff',()=>{clearInterval(typing);effect='home';P=[];$('card').className='';$('home').style.display='';busy=false;release();$('stage').className='';$('note').textContent='Tap your gift';$('next').style.visibility='hidden';});
loop();
</script></body></html>"""

page = HTML.replace("__DATA__", json.dumps(FRIENDS)).replace("__ME__", json.dumps(MY_NAME))
out = Path(__file__).with_name("newyear_2027.html")
out.write_text(page, encoding="utf-8")
webbrowser.open(out.resolve().as_uri())
print("Created:", out)