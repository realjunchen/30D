// 夢想板直接長在頁面裡：高度跟著內容走，做完在同一頁接到下一段
{
const $=i=>document.getElementById(i),f=$('dreamf'),box=$('dream');
const FIX=box.dataset.page==='challenge'?{
'不知道要拍什麼':['你擔心不知道要拍什麼','一對一 90 分鐘，我直接看你的帳號，一起把第一支定下來。'],
'沒有時間':['你擔心沒有時間','先守住你排好的那個時段。真的很忙，拍 4–7 秒也算。'],
'做了沒反應':['你擔心做了沒反應','帶著作品到社群問。你做了，我們一起看哪裡要調。'],
'一個人撐不下去':['你擔心一個人撐不下去','卡住就問，問到會為止。每一步，你都不是一個人。'],
'':['第一步，你已經做完了','接下來，每天拍 4–7 秒，把它做出來。']}:{
'不知道要拍什麼':['你擔心不知道要拍什麼','你剛剛寫下的目標，就是你的主題。每天的任務會告訴你今天拍哪一段。'],
'沒有時間':['你擔心沒有時間','先守住你排好的那個時段。真的很忙，就做你寫下的最小那一步。'],
'做了沒反應':['你擔心做了沒反應','帶著作品來每週五的 QA，我們一起看哪裡要調，下週只改一個地方。'],
'一個人撐不下去':['你擔心一個人撐不下去','每天有任務，卡住就在社群問，我本人回。每週五大家一起復盤。'],
'':['第一步，你已經做完了','接下來只要把它做出來。每天有任務，卡住有人陪你看。']};
const echo=(g,a)=>{const e=$('echo');if(!e||!g||!a)return;$('eg').textContent=g;$('ea').textContent=a;e.hidden=false};
const top=()=>box.scrollIntoView();
addEventListener('message',e=>{const d=e.data;if(e.source!==f.contentWindow||!d||!d.dream)return;
 if(d.dream==='size'){f.style.height=d.h+'px';return}
 if(d.dream==='step'){const y=f.getBoundingClientRect().top;scrollTo({top:scrollY+y-70,behavior:'instant'});return}
 if(d.dream!=='done')return;
 $('ask').hidden=true;$('mine').hidden=false;$('mi').src=d.img;$('mg').textContent=d.goal;$('mw').textContent='你決定，'+d.when;$('ma').textContent=d.act;const x=FIX[d.stuck]||FIX[''];$('mh').textContent=x[0];$('mp').textContent=x[1];echo(d.goal,d.act);top();$('dream-title').focus({preventScroll:true})});
$('redo').onclick=()=>{$('mine').hidden=true;$('ask').hidden=false;top()};
try{const s=JSON.parse(localStorage.getItem('dream2027v2')||'null');if(s&&s.step===5)echo(s.goal,s.act)}catch(e){}
}
