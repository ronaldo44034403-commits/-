import os, html, json, hmac, hashlib, sqlite3, threading
from urllib.parse import parse_qsl
from flask import Flask, request, jsonify, Response
import telebot
from telebot import types, apihelper

SKIN = [20, 40, 70, 150, 300, 500, 1500, 3000, 5000, 15000, 30000, 40000, 150000, 400000, 1000000, 8000, 120000, 250000, 2500000, 2000000, 20000000, 150000000, 1000000000, 10000000000, 500000000000, 5000000000000, 50000000000000, 1000000000000000, 10000000000000000]  # = цены скинов в index.html
HTML = r'''<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,user-scalable=no"><link href="https://fonts.googleapis.com/css2?family=Press+Start+2P&display=swap" rel="stylesheet"><title>Snow Clicker</title>
<script src="https://telegram.org/js/telegram-web-app.js"></script>
<style>
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent;user-select:none}
body{margin:0;height:100vh;background:linear-gradient(#0b1d3a,#1c3f7a);color:#fff;font-family:system-ui,sans-serif;overflow:hidden}
#top{text-align:center;padding:14px 0 6px}#bal{font-size:34px;font-weight:700}#cps{opacity:.7;font-size:13px}
.pg{display:none;height:calc(100vh - 110px);overflow:auto;padding:0 12px 100px}.pg.on{display:block}
#tap{display:block;margin:40px auto 10px;width:260px;height:260px;border-radius:50%;border:4px solid #fff6;padding:0;background:radial-gradient(#8fc3ff,#2a5bd7);box-shadow:0 0 50px #7ab8ff88;transition:transform .08s}
#tap:active{transform:scale(.93)}#tap svg{width:100%;height:100%}
.card{display:flex;gap:10px;align-items:center;background:#ffffff18;border-radius:16px;padding:10px;margin:8px 0}
.ic{font-size:30px;width:44px;text-align:center}.card b{display:block}.card small{opacity:.7}
.card button,.big{margin-left:auto;border:0;border-radius:12px;padding:9px 11px;background:#fff;color:#123;font-weight:700}
button:disabled{opacity:.4}.own{opacity:.5}
.big{display:block;margin:12px auto;padding:12px 24px;font-size:16px}
#ar{height:64px;display:flex;align-items:center;gap:14px;padding:0 40px 0 16px;background:#777;clip-path:polygon(0 0,90% 0,100% 50%,90% 100%,0 100%);font-size:20px;margin-top:20px}
#ar.on{background:linear-gradient(90deg,#ff9800,#ff5722)}
#nav{position:fixed;bottom:14px;left:50%;transform:translateX(-50%);width:min(390px,96vw);height:64px;display:flex;border-radius:32px;background:#ffffff1f;backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);border:1px solid #fff4;touch-action:none}
#nav i{flex:1;display:grid;place-items:center;font-style:normal;font-size:22px;position:relative;z-index:2}
#blob{position:absolute;top:4px;height:54px;width:14.2857%;border-radius:30px;background:#ffffff40;backdrop-filter:blur(6px) brightness(1.4);-webkit-backdrop-filter:blur(6px) brightness(1.4);box-shadow:inset 0 0 12px #fff8,0 4px 14px #0005;transition:left .7s cubic-bezier(.3,1.6,.5,1),transform .35s;z-index:1}
#blob.d{transition:left .12s linear,transform .3s;transform:scale(1.25,1.12)}
.f{position:fixed;pointer-events:none;font-weight:700;font-size:22px;animation:up .8s forwards;z-index:9}
@keyframes up{to{transform:translateY(-90px);opacity:0}}
body::before{content:"";position:fixed;inset:0;background:radial-gradient(2px 2px at 20% 10%,#fff,transparent),radial-gradient(3px 3px at 60% 30%,#fff,transparent),radial-gradient(2px 2px at 80% 70%,#fff,transparent),radial-gradient(2px 2px at 35% 80%,#fff,transparent);background-size:200px 200px;animation:sn 8s linear infinite;opacity:.6;pointer-events:none}@keyframes sn{to{background-position:60px 200px}}
h3{margin:14px 0 6px}.g{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}.g>div{text-align:center}
.sk{flex:0 0 90px;margin:0 5px;padding:8px 4px;border-radius:14px;text-align:center;background:linear-gradient(160deg,color-mix(in srgb,var(--c) 45%,#0b1d3a),#0b1d3a);border:2px solid var(--c);box-shadow:0 0 14px color-mix(in srgb,var(--c) 60%,transparent),inset 0 0 12px #fff2}.sk small,.sk b{display:block;font-size:11px}
#rl{position:relative;overflow:hidden;margin:10px 0;height:128px;border-radius:14px;background:#0006}#st{display:flex;padding:8px 0;width:max-content}#rl u{position:absolute;left:50%;top:0;bottom:0;width:3px;background:#ffd400;box-shadow:0 0 10px #ffd400}
#wh{position:relative;width:200px;height:200px;margin:10px auto;border-radius:50%}#wh::after{content:"";position:absolute;inset:22%;border-radius:50%;background:#14305e}#pt{position:absolute;left:calc(50% - 2px);top:0;width:4px;height:50%;background:#fff;transform-origin:50% 100%;z-index:2;border-radius:2px}#wh b{position:absolute;inset:0;display:grid;place-items:center;font-size:26px;z-index:3}
img.px{image-rendering:pixelated}#sn{width:86%;height:86%;margin-top:6%}
#bal,h3,button,.sk b{font-family:'Press Start 2P',monospace}#bal{font-size:20px}button{font-size:10px}.big{font-size:12px}h3{font-size:12px}.sk b{font-size:8px}
.card,.card button,.big{border-radius:0;box-shadow:3px 3px 0 #000}.sk{border-radius:0;box-shadow:3px 3px 0 #000}
#me{font-size:10px;opacity:.85;margin-bottom:6px;font-family:'Press Start 2P',monospace}
</style></head><body>
<div id="top"><div id="me"></div><div id="bal">0 ★</div><div id="cps"></div></div>
<div class="pg on" id="p0"><button id="tap"><img id=sn class=px></button><div id="act" style="text-align:center;font-size:13px;opacity:.8"></div></div>
<div class="pg" id="p1"></div><div class="pg" id="p2"></div><div class="pg" id="p3"></div><div class="pg" id="p4"></div><div class="pg" id="p5"></div><div class="pg" id="p6"></div>
<div id="nav"><div id="blob"></div><i><svg width="30" viewBox="0 0 24 24"><path d="M3 12 12 4l9 8v9H3z" fill="#e33"/><path d="M1.5 12.5 12 3l10.5 9.5-1.5 1L12 6 3 13.5z" fill="#fff"/><rect x="10" y="14" width="4" height="7" fill="#fc3"/><circle cx="18" cy="6" r="1.2" fill="#fff"/></svg></i><i>🎄</i><i>⚡</i><i>🎁</i><i>📦</i><i>🔮</i><i>🏆</i></div>
<script>
const tg=Telegram.WebApp;tg.ready();tg.expand();const $=id=>document.getElementById(id);
const f=n=>{for(const[v,s]of[[1e12,'T'],[1e9,'B'],[1e6,'M'],[1e3,'K']])if(n>=v)return+(n/v).toFixed(2)+s;return Math.floor(n)};
const U=`❄️|Снежный тычок|Лёгкое касание
🧤|Тёплые варежки|Клик увереннее
☃️|Снежок в руке|Лепим комочек
🧣|Шарф удачи|Грейся и кликай
🥕|Морковный бонус|Нос торчком
🎩|Шляпа мастера|Фокус со звёздами
🛷|Быстрые санки|Разгоняем доход
🔔|Бубенчики|Звон приносит звёзды
🎁|Мешок подарков|Подарки сыплются
🎄|Волшебная ёлка|Огни манят звёзды
🕯️|Свечка у окна|Тёплый свет
🍪|Имбирное печенье|Сладкая энергия
🦌|Олень-помощник|Тянет за собой
🧦|Носок желаний|Полон звёзд
🏔️|Снежная гора|Лавина кликов
🔮|Снежный шар|Видит будущее
⛸️|Коньки|Скользим быстрее
🍫|Горячий шоколад|Бодрит пальцы
🪄|Палочка феи|Взмах — звёзды
🧙|Ученик Деда Мороза|Учится магии
🌨️|Метель|Звёзды вихрем
🏡|Уютный домик|Дом полон звёзд
🥶|Ледяной палец|Морозный клик
🎿|Лыжный след|Путь к звёздам
🛎️|Колокол праздника|Гулкий звон
🎆|Салют|Взрыв звёзд
🧊|Ледяной куб|Холодный расчёт
🐧|Пингвин-шахтёр|Копает звёзды
🐻‍❄️|Белый медведь|Сила севера
🌲|Хвойный лес|Лес звёзд
🥂|Праздничный тост|За звёзды!
📜|Список желаний|Скоро исполнится
🕰️|Бой курантов|Полночь близко
🌌|Северное сияние|Небо щедро
🚀|Ракета в небо|Вперёд к звёздам
🛰️|Звёздный спутник|Ловит сигналы
🌙|Лунный свет|Тихая магия
☄️|Комета|Хвост из звёзд
🪐|Ледяная планета|Свой мир
👑|Корона зимы|Правь снегом
🐉|Ледяной дракон|Дыхание мороза
⚡|Ледяная молния|Удар по звёздам
🌀|Снежный вихрь|Крутит звёзды
💎|Кристалл льда|Чистая сила
🔱|Трезубец Мороза|Власть над стужей
🏰|Ледяной замок|Крепость звёзд
🌠|Звездопад|Дождь из звёзд
🎇|Новогодний фейерверк|Небо в огнях
🌟|Звезда на макушке|Венец ёлки
♾️|Вечная зима|Бесконечный клик`.split('\n').map(l=>{const[ic,n,d]=l.split('|');return{ic,n,d}});
const C=[0,50,200,250,450,700,850,1000,5000,15000],G=[1,10,50,65,100,150,220,300,450,2500];
for(let i=10;i<50;i++){C[i]=Math.round(C[i-1]*1.6/100)*100;G[i]=Math.round(G[i-1]*1.4)}
const B=`🥶|Двойной мороз|Звёзды вдвое быстрее|500|x|2|120
🌟|Звёздный шторм|Шторм сыплет звёзды|10000|+|500|90
🔥|Тройной огонь|Жарко и быстро|700|x|3|30
🧤|Тёплый старт|Разогрев пальцев|300|+|20|60
❄️|Долгая метель|Долго и стабильно|3000|x|2|300
🍪|Печенье силы|Заряд сладкой энергии|1500|+|100|60
🦌|Упряжка|Олени рвутся вперёд|2500|x|4|25
🎅|Дед Мороз|Подарки для тебя|6000|x|5|20
🌌|Сияние|Небо вспыхивает|15000|x|10|15
🎄|Огни ёлки|Гирлянда на максимум|20000|+|1000|45
👑|Королевский час|Правь долго|25000|x|3|600
🧙|Магия зимы|Заклинание удачи|40000|x|6|40
🎁|Подарочный залп|Мешок вверх дном|50000|+|3000|30
🚀|Ракета|Взлёт к звёздам|100000|x|20|10
☄️|Комета|Хвост из звёзд|150000|+|8000|20`.split('\n').map(l=>{const[ic,n,d,c,t,v,s]=l.split('|');return{ic,n,d,c:+c,t,v:+v,s:+s}});
let S={s:0,u:[0],b:{},st:0,last:0,rs:0,i:{}},cur=0;
const day=()=>Math.floor(Date.now()/864e5);
function pw(){let a=0,ad=0,m=1,n=Date.now();S.u.forEach(i=>a+=G[i]);
for(const k in S.b)if(S.b[k]>n){const b=k=='d'?{t:'x',v:30}:B[k];b.t=='x'?m*=b.v:ad+=b.v}return(a+ad)*m}
function upd(){$('bal').textContent=f(S.s)+' ★';$('cps').textContent='+'+f(pw())+' за клик';
document.querySelectorAll('[data-c]').forEach(b=>b.disabled=S.s<b.dataset.c);
document.querySelectorAll('[data-t]').forEach(e=>{const t=S.b[e.dataset.t]-Date.now();e.textContent=t>0?' ⏳'+Math.ceil(t/1e3)+'с':''});
const a=Object.keys(S.b).filter(k=>S.b[k]>Date.now()).length;$('act').textContent=a?'⚡ Активных бустов: '+a:''}
$('tap').onpointerdown=e=>{const p=pw();S.s+=p;const s=document.createElement('span');s.className='f';s.textContent='+'+f(p)+' ★';s.style.left=e.clientX-20+'px';s.style.top=e.clientY-40+'px';document.body.appendChild(s);setTimeout(()=>s.remove(),800);tg.HapticFeedback&&tg.HapticFeedback.impactOccurred('light');upd()};
function ups(){$('p1').innerHTML=U.map((u,i)=>{const o=S.u.includes(i);return`<div class="card ${o?'own':''}"><div class=ic>${pi(u.ic)}</div><div><b>${u.n}</b><small>${u.d}<br>+${f(G[i])} за клик</small></div>${o?'<span style="margin-left:auto">✔</span>':`<button data-c=${C[i]} onclick=buy(${i})>${C[i]?f(C[i])+' ★':'Free'}</button>`}</div>`}).join('');upd()}
function buy(i){if(S.s>=C[i]&&!S.u.includes(i)){S.s-=C[i];S.u.push(i);ups();save()}}
function boosts(){$('p2').innerHTML=B.map((b,i)=>`<div class=card><div class=ic>${pi(b.ic)}</div><div><b>${b.n}</b><small>${b.d}<br>${b.t=='x'?'×'+b.v:'+'+f(b.v)+' за клик'} · ${b.s}с<em data-t=${i}></em></small></div><button data-c=${b.c} onclick=buyB(${i})>${f(b.c)} ★</button></div>`).join('');upd()}
function buyB(i){const b=B[i];if(S.s<b.c)return;S.s-=b.c;S.b[i]=Math.max(Date.now(),S.b[i]||0)+b.s*1e3;upd();save()}
function rew(){const d=day(),lost=S.last&&d-S.last>1,done=S.last==d,n=(lost?0:S.st)+(done?0:1);return{d,lost,done,n,r:25*2**(Math.min(n,10)-1),x:n%3==0}}
function daily(){const{lost,done,n,r,x}=rew();$('p3').innerHTML=`<div id=ar class="${done?'on':''}"><span>🔥 ${lost?0:S.st}</span><b>День ${done?S.st:n}</b></div><p style="margin:6px 20px">┃ ${done?'Сегодня получено ✔':'Награда: '+f(r)+' ★'+(x?' + ×30 на 2 мин':'')}</p>${done?'':'<button class=big onclick=claim()>Забрать</button>'}${lost&&S.rs<5?`<button class=big onclick=rest()>Вернуть серию (осталось ${5-S.rs} из 5)</button>`:''}`}
function claim(){const{d,n,r,x}=rew();S.s+=r;if(x)S.b.d=Math.max(Date.now(),S.b.d||0)+12e4;S.st=n;S.last=d;daily();upd();save()}
function rest(){S.last=day()-1;S.rs++;daily();save()}
function go(i){cur=i;document.querySelectorAll('.pg').forEach((p,j)=>p.classList.toggle('on',j==i));const F=[0,ups,boosts,daily,cases,upg,lead][i];F&&F()}
const K=`❄️|Снежинка|0|20
🧦|Носок с подарком|0|40
🍪|Пряничный человечек|0|70
🔔|Серебряный колокольчик|1|150
🧣|Шарф Снегурочки|1|300
🕯️|Свеча желаний|1|500
☃️|Снеговик|2|1500
🦌|Северный олень|2|3000
🎁|Подарок под ёлкой|2|5000
🛷|Сани Деда Мороза|3|15000
🎄|Золотая ёлка|3|30000
🧝|Эльф-мастер|3|40000
🎅|Дед Мороз|4|150000
🌟|Звезда Рождества|4|400000
🐉|Ледяной дракон|4|1000000
🧸|Новогодний мишка|2|8000
🏅|Медаль Нового года|3|120000
🎠|Ёлочная карусель|3|250000
🏰|Ледяной замок|4|2500000
🧊|Вечный лёд|4|2000000
🪐|Ледяная планета|5|20000000
🌌|Северное сияние|5|150000000
☄️|Комета желаний|5|1000000000
🚀|Рождественская ракета|5|10000000000
🌠|Звездопад|6|500000000000
👑|Корона зимы|6|5000000000000
🔱|Трезубец Мороза|6|50000000000000
💎|Кристалл вселенной|6|1000000000000000
♾️|Вечная зима|6|10000000000000000`.split('\n').map(l=>{const[ic,n,r,v]=l.split('|');return{ic,n,r:+r,v:+v}});
const RC=['#9aa7b5','#5ec26a','#4a90ff','#b25cff','#ffb300','#ff4d6d','#00e5ff'],RN=['Обычный','Необычный','Редкий','Эпический','Легендарный','Мифический','Космический'];
const CS=[['📦','Снежный кейс',500,[65,28,6.5,.5,0,0,0]],['🎁','Праздничный кейс',5000,[30,38,24,7.7,.3,0,0]],['👑','Королевский кейс',50000,[0,20,45,32,3,0,0]],['❄️','Метелица',2e5,[0,10,45,35,10,0,0]],['🌌','Полярный кейс',5e7,[0,0,10,40,48.5,1.5,0]],['🪐','Космический кейс',1e10,[0,0,0,20,50,29.9998,.0002]]];
const sk=i=>{const k=K[i];return`<div class=sk style="--c:${RC[k.r]}">${pi(k.ic,56)}<small>${k.n}</small><b>${f(k.v)} ★</b></div>`};
function roll(c){let x=Math.random()*100,t=0;for(;t<6;t++){if(x<c[3][t])break;x-=c[3][t]}while(!c[3][t]&&t>0)t--;const a=[];K.forEach((k,i)=>k.r==t&&a.push(i));return a[Math.random()*a.length|0]}
let busy=0,ua=null,ub=null;
function inv(){return Object.keys(S.i).filter(i=>S.i[i]>0).map(i=>`<div onclick=sell(${i})>${sk(i)}<small>×${S.i[i]} · продать</small></div>`).join('')||'<small>Пусто</small>'}
function cases(){$('p4').innerHTML=CS.map((c,i)=>`<div class=card><div class=ic>${pi(c[0])}</div><div><b>${c[1]}</b><small>лучший дроп: ${RN[c[3].findLastIndex(w=>w>0)]}</small></div><button data-c=${c[2]} onclick=openC(${i})>${f(c[2])} ★</button></div>`).join('')+'<div id=rl><div id=st></div><u></u></div><div id=res></div><h3>Инвентарь</h3><div class=g>'+inv()+'</div>';upd()}
function sell(i){if(busy||!S.i[i])return;S.i[i]--;S.s+=K[i].v;cases();save()}
function openC(n){const c=CS[n];if(busy||S.s<c[2])return;busy=1;S.s-=c[2];const w=roll(c),a=[];for(let j=0;j<40;j++)a.push(j==34?w:roll(c));const st=$('st');st.innerHTML=a.map(sk).join('');const W=st.parentNode.clientWidth;st.style.transition='none';st.style.transform='translateX(0)';st.offsetWidth;st.style.transition='transform 5s cubic-bezier(.1,.7,.1,1)';st.style.transform=`translateX(${W/2-(3450+Math.random()*60-30)}px)`;tg.HapticFeedback&&tg.HapticFeedback.impactOccurred('medium');setTimeout(()=>{S.i[w]=(S.i[w]||0)+1;busy=0;cases();$('res').innerHTML='Выпало: <div class=g style="grid-template-columns:1fr 1fr 1fr"><div></div>'+sk(w)+'</div>';tg.HapticFeedback&&tg.HapticFeedback.notificationOccurred('success');save()},5200)}
let us=0;
const stv=()=>(ua!=null?K[ua].v:0)+us;
function stk(p){us=Math.floor(S.s*p);upg()}
function upg(){const own=Object.keys(S.i).filter(i=>S.i[i]>0),sv=stv(),ch=sv>0&&ub!=null?Math.min(75,sv/K[ub].v*95):0;
$('p5').innerHTML=`<h3>🔮 Апгрейдер</h3><div id=wh style="background:conic-gradient(#4caf50 ${ch*3.6}deg,#e53935 0)"><div id=pt></div><b>${ch.toFixed(1)}%</b></div><div class=card><div>Ставка: <b>${f(us)} ★</b></div><div style="margin-left:auto;display:flex;gap:4px">${[0,.25,.5,1].map(p=>`<button onclick=stk(${p})>${p*100}%</button>`).join('')}</div></div><div class=g style="grid-template-columns:1fr 1fr"><div onclick="ua=null;upg()">${ua!=null?sk(ua):'<small>Скин (по желанию)</small>'}</div><div>${ub!=null?sk(ub):'<small>Выбери цель</small>'}</div></div>${ch?'<button class=big onclick=spin()>Крутить</button>':''}<h3>Твои скины</h3><div class=g>${own.map(i=>`<div onclick="ua=${i};upg()">${sk(i)}</div>`).join('')||'<small>Скинов нет</small>'}</div><h3>Цели</h3><div class=g>${sv>0?K.map((k,i)=>true?`<div onclick="ub=${i};upg()">${sk(i)}</div>`:'').join(''):''}</div>`}
function spin(){if(busy||ub==null)return;us=Math.min(us,Math.floor(S.s));const sv=stv();if(sv<=0)return;const ch=Math.min(75,sv/K[ub].v*95);busy=1;S.s-=us;if(ua!=null)S.i[ua]--;const a=Math.random()*360,win=a<ch*3.6,p=$('pt');p.style.transition='transform 3s cubic-bezier(.2,.8,.2,1)';p.style.transform=`rotate(${1440+a}deg)`;setTimeout(()=>{if(win)S.i[ub]=(S.i[ub]||0)+1;busy=0;ua=null;us=0;ub=null;upg();$('p5').insertAdjacentHTML('afterbegin','<h3>'+(win?'🎉 Успех!':'💥 Ставка сгорела')+'</h3>');upd();save()},3200)}
async function lead(){$('p6').innerHTML='<h3>🏆 Топ-3 богатейших</h3>';try{const r=await post('/api/top',{});$('p6').innerHTML+=r.top.map((t,i)=>`<div class=card><div class=ic>${['🥇','🥈','🥉'][i]}</div><b style="${t.name==ME?'color:#ffd400':''}">${t.name}</b><b style="margin-left:auto">${f(t.wealth)} ★</b></div>`).join('')||'<small>Пока никого</small>'}catch(e){}}
const PC={};
function ol(c){const n=c.width,x=c.getContext('2d'),d=x.getImageData(0,0,n,n),p=d.data,o=new Uint8ClampedArray(p),A=(X,Y)=>X>=0&&Y>=0&&X<n&&Y<n&&p[(Y*n+X)*4+3];for(let y=0;y<n;y++)for(let i=0;i<n;i++){const k=(y*n+i)*4;if(p[k+3]){if(!A(i-1,y-1)||!A(i,y-1)||!A(i-1,y))for(let j=0;j<3;j++)o[k+j]=p[k+j]+50;else if(!A(i+1,y+1)||!A(i,y+1)||!A(i+1,y))for(let j=0;j<3;j++)o[k+j]=p[k+j]*.7;continue}if([[1,0],[-1,0],[0,1],[0,-1]].some(([a,b])=>A(i+a,y+b))){o[k]=16;o[k+1]=24;o[k+2]=40;o[k+3]=255}}d.data.set(o);x.putImageData(d,0,0)}
function pi(e,s=44){const k=e+s;if(!PC[k]){const c=document.createElement('canvas');c.width=c.height=32;const x=c.getContext('2d');x.font='24px sans-serif';x.textAlign='center';x.textBaseline='middle';x.fillText(e,16,17);const d=x.getImageData(0,0,32,32),p=d.data;for(let i=0;i<p.length;i+=4){p[i+3]=p[i+3]>110?255:0;for(let j=0;j<3;j++)p[i+j]=Math.round(p[i+j]/51)*51}x.putImageData(d,0,0);ol(c);PC[k]=c.toDataURL()}return`<img class=px src="${PC[k]}" style="width:${s}px;height:${s}px">`}
(()=>{const G='.......WW....... ......RRRRR..... .....RRRRRRR.... ....WWWWWWWWW... .....WWWWWWW.... .....WKWWWKW.... .....WWWOOOOO... .....WPWWWPW.... ....RRRRRRRRR... ..N.WWWWWRRW.N.. .NN.WWWWWRRW.NN. ...WWWWWWWWWW... ..WWWWWKWWWWWW.. ..WWWWWWWWWWWW.. ..WWWWWKWWWWWW.. ...BBBBBBBBBB...'.split(' '),m={W:'#fff',B:'#9fc2ec',K:'#111',O:'#ff8a00',R:'#e02424',N:'#7a4a1e',P:'#ff9bb0'},c=document.createElement('canvas');c.width=c.height=18;const x=c.getContext('2d');G.forEach((r,y)=>[...r].forEach((h,i)=>{if(m[h]){x.fillStyle=m[h];x.fillRect(i+1,y+1,1,1)}}));ol(c);$('sn').src=c.toDataURL()})();
const U0=(tg.initDataUnsafe||{}).user||{},ME=U0.username?'@'+U0.username:(U0.first_name||'Игрок');
$('me').innerHTML=(U0.photo_url?`<img class=px src="${U0.photo_url}" style="width:22px;height:22px;vertical-align:middle;margin-right:6px">`:'')+ME.replace(/</g,'&lt;');
const nav=$('nav'),blob=$('blob');let drag=0;
function mv(e){const r=nav.getBoundingClientRect(),w=r.width/7,x=e.clientX-r.left;blob.style.left=Math.max(0,Math.min(r.width-w,x-w/2))+'px';const i=Math.max(0,Math.min(6,Math.floor(x/w)));if(i!=cur)go(i)}
nav.onpointerdown=e=>{drag=1;nav.setPointerCapture(e.pointerId);blob.classList.add('d');mv(e)};
nav.onpointermove=e=>drag&&mv(e);
nav.onpointerup=nav.onpointercancel=()=>{drag=0;blob.classList.remove('d');blob.style.left=cur*100/7+'%'};
const post=(u,b)=>fetch(u,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(b)}).then(r=>r.json());
function save(){localStorage.s=JSON.stringify(S);if(tg.initData)post('/api/save',{initData:tg.initData,state:S}).then(r=>{if(r.gift){S.s+=r.gift;upd()}}).catch(()=>{})}
(async()=>{try{const l=tg.initData?(await post('/api/load',{initData:tg.initData})).state:JSON.parse(localStorage.s||'null');if(l)S=Object.assign(S,l)}catch(e){}
blob.style.left='0%';upd();setInterval(upd,500);setInterval(save,5000)})();
</script></body></html>
'''

TOKEN = os.environ.get("BOT_TOKEN", "1780243395:wL-G-sgIjvamZP-pJ-oqiOmACfMvd7260Vx")
URL = os.environ.get("WEBAPP_URL") or os.environ.get("RENDER_EXTERNAL_URL", "")          # https://твой-проект.up.railway.app
DB = os.environ.get("DB_PATH", "data.db")  # на Railway смонтируй Volume и укажи путь к нему
API = os.environ.get("TG_API", "http://16.16.70.24:2600")
apihelper.API_URL = API + "/bot{0}/{1}"
apihelper.FILE_URL = API + "/file/bot{0}/{1}"
bot = telebot.TeleBot(TOKEN)
app = Flask(__name__, static_folder=None)
lock = threading.Lock()

def db():
    c = sqlite3.connect(DB)
    c.execute("create table if not exists p(uid integer primary key, state text)")
    c.execute("create table if not exists w(uid integer primary key, name text, wealth integer)")
    c.execute("create table if not exists g(uid integer, amount integer)")
    return c

def uid(init):
    d = dict(parse_qsl(init)); h = d.pop("hash", "")
    s = "\n".join(f"{k}={v}" for k, v in sorted(d.items()))
    key = hmac.new(b"WebAppData", TOKEN.encode(), hashlib.sha256).digest()
    if hmac.compare_digest(hmac.new(key, s.encode(), hashlib.sha256).hexdigest(), h):
        return json.loads(d["user"])

@app.route("/")
def index():
    return Response(HTML, mimetype="text/html")

@app.route("/api/load", methods=["POST"])
def load():
    u = uid(request.json.get("initData", ""))
    if not u: return jsonify(error=1), 403
    with lock, db() as c:
        r = c.execute("select state from p where uid=?", (u["id"],)).fetchone()
    return jsonify(state=json.loads(r[0]) if r else None)

@app.route("/api/save", methods=["POST"])
def save():
    j = request.json; u = uid(j.get("initData", ""))
    if not u: return jsonify(error=1), 403
    s = j["state"]
    w = int(s.get("s", 0)) + sum(SKIN[int(k)] * max(0, int(n)) for k, n in s.get("i", {}).items() if int(k) < len(SKIN))
    nm = html.escape(("@" + u["username"]) if u.get("username") else u.get("first_name", "Игрок"))[:25]
    with lock, db() as c:
        c.execute("insert or replace into p values(?,?)", (u["id"], json.dumps(s)))
        c.execute("insert or replace into w values(?,?,?)", (u["id"], nm, w))
        g = c.execute("select coalesce(sum(amount),0) from g where uid=?", (u["id"],)).fetchone()[0]
        c.execute("delete from g where uid=?", (u["id"],))
    return jsonify(ok=1, gift=g)

@bot.message_handler(commands=["start"])
def start(m):
    k = types.InlineKeyboardMarkup()
    k.add(types.InlineKeyboardButton("☃️ Играть", web_app=types.WebAppInfo(URL)))
    bot.send_message(m.chat.id, "❄️ Кликай по снеговику, копи звёзды и прокачивайся!", reply_markup=k)

ADMINS = {5069496895, 8869664157}

@bot.message_handler(commands=["stats", "give", "broadcast"], func=lambda m: m.from_user.id in ADMINS)
def admin(m):
    cmd, _, arg = m.text.partition(" ")
    cmd = cmd.split("@")[0]
    if cmd == "/stats":
        with lock, db() as c:
            n, s = c.execute("select count(*), coalesce(sum(wealth),0) from w").fetchone()
        bot.reply_to(m, f"👥 Игроков: {n}\n💰 Общее богатство: {s:,} ★")
    elif cmd == "/give":
        try:
            i, a = arg.split()
            i, a = int(i), int(a)
        except ValueError:
            return bot.reply_to(m, "Формат: /give ID количество")
        with lock, db() as c:
            c.execute("insert into g values(?,?)", (i, a))
        bot.reply_to(m, f"✅ {a:,} ★ игроку {i} придут при следующей синхронизации")
    else:
        with lock, db() as c:
            ids = [r[0] for r in c.execute("select uid from w")]
        ok = 0
        for i in ids:
            try:
                bot.send_message(i, arg)
                ok += 1
            except Exception:
                pass
        bot.reply_to(m, f"📢 Отправлено: {ok}/{len(ids)}")

def top3():
    with lock, db() as c:
        return [{"name": n, "wealth": w} for n, w in c.execute("select name,wealth from w order by wealth desc limit 3")]

@app.route("/api/top", methods=["POST"])
def api_top():
    return jsonify(top=top3())

@bot.message_handler(commands=["top"])
def top_cmd(m):
    t = top3()
    txt = "🏆 Топ-3 богатейших:\n" + "\n".join(f"{'🥇🥈🥉'[i]} {x['name']} — {x['wealth']:,} ★" for i, x in enumerate(t)) if t else "Пока никого"
    bot.send_message(m.chat.id, txt)

if __name__ == "__main__":
    try:
        bot.set_chat_menu_button(menu_button=types.MenuButtonWebApp("☃️ Играть", types.WebAppInfo(URL)))
    except Exception as e:
        print(e)
    threading.Thread(target=bot.infinity_polling, daemon=True).start()
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))
