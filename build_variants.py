#!/usr/bin/env python3
"""Rebuild ManyChat button pages from the main pages. Run after editing index.html or checkup/index.html:
   python3 build_variants.py
checkup/idea/  checkup/grow/  system/  are static copies with their own opening text."""
import re, os
def prefix(h, add):
    def fix(m):
        attr, q, url = m.group(1), m.group(2), m.group(3)
        if re.match(r'(https?:|mailto:|tel:|data:|#|/|javascript:)', url) or url=='' : return m.group(0)
        return f'{attr}={q}{add}{url}{q}'
    return re.sub(r'\b(src|href|poster)=(["\'])([^"\']*)\2', fix, h)
def must(h,a,b):
    assert a in h, a[:60]; return h.replace(a,b,1)

CHECK = '''<style>
.chk>div{display:grid;gap:18px}.chk fieldset{border:1px solid var(--line);border-radius:14px;margin:0;padding:18px 16px;background:rgba(255,255,255,.04);min-width:0}.chk legend{float:left;width:100%;padding:0;font-weight:800;font-size:17px;line-height:1.6;margin-bottom:12px}.chk legend+*{clear:both}
.yn{display:grid;grid-template-columns:1fr 1fr;gap:10px}.yn button{min-height:50px;border:1px solid var(--line);background:rgba(255,255,255,.06);color:inherit;border-radius:10px;font:inherit;font-weight:700;cursor:pointer}.yn [aria-pressed=true]{background:#f4cf45;border-color:#f4cf45;color:#081629}
.res{border:1px solid rgba(244,207,69,.5);border-radius:14px;background:rgba(244,207,69,.07);padding:20px;display:grid;gap:12px}.res[hidden]{display:none}.res p{margin:0}.res h3{margin:0;font-size:23px;line-height:1.5;color:#f4cf45}
</style>
<section class="why chk" id="check"><div><h2><span class="heading-phrase">打開最近 5 支，</span><span class="heading-phrase">回答三題。</span></h2>
<fieldset><legend>這 5 支，是講給同一種人聽的嗎？</legend><div class="yn"><button type="button">是</button><button type="button">不確定</button></div></fieldset>
<fieldset><legend><span class="heading-phrase">反應最好的那支，</span><span class="heading-phrase">你有再拍一支類似的嗎？</span></legend><div class="yn"><button type="button">有</button><button type="button">還沒有</button></div></fieldset>
<fieldset><legend>看完的人，知道下一步可以做什麼嗎？</legend><div class="yn"><button type="button">知道</button><button type="button">不確定</button></div></fieldset>
<div class="res" id="res" role="status" hidden><p>你的下一支，先調這裡</p><h3 id="rh"></h3><p id="rp"></p><a class="btn" href="#offer">帶著這 5 支，跟我一起看</a><p>還想重新定方向？<a href="../2027/">先做 2027 夢想板</a></p></div></div></section>
'''
JS = '''<script>{
const Q=[...document.querySelectorAll('.chk fieldset')],A=[null,null,null],R=[['先選一種人','下一支，只講給他一個人聽。想一個你真的認識的人，用平常跟他講話的方式說。'],['把最好的那支，再拍一次','主題不變，換一個場景或換一個開頭。先確認大家喜歡的是什麼。'],['結尾多留一句話','告訴看完的人可以做什麼：留言一個字、存起來，或追蹤看下一集。一支只放一個。'],['方向對了，繼續發','三題你都答得出來。接下來帶著數據，一起看哪一支值得放大。']];
Q.forEach((f,i)=>f.querySelectorAll('button').forEach((b,j)=>{b.setAttribute('aria-pressed',false);b.onclick=()=>{A[i]=j;f.querySelectorAll('button').forEach((x,n)=>x.setAttribute('aria-pressed',n===j));if(A.includes(null)){Q[A.indexOf(null)].scrollIntoView({block:'center'});return}const r=R[A.includes(1)?A.indexOf(1):3],e=document.getElementById('res');document.getElementById('rh').textContent=r[0];document.getElementById('rp').textContent=r[1];e.hidden=false;e.scrollIntoView({block:'center'})}}));
}
</script>'''
# challenge page variants
src=open('checkup/index.html',encoding='utf-8').read()
DEF_T='<span class="hero-title-line">今晚睡覺前，</span><span class="hero-title-line hl">開一個全新的 IG 帳號。</span>'
DEF_L='<p class="lead" id="heroLead">封鎖所有認識的人，每天拍 4–7 秒的生活碎片。不用腳本，不用露臉。買杯咖啡、開車、走路，都是你的素材。</p>'
V={'idea':(['不知道拍什麼？','你的目標，','就是你的主題。'],'先寫下你想過的生活，再拍你正在做的事。買咖啡、走路、窗外，4 到 7 秒就是一支。不用腳本，不用露臉。'),
   'grow':(['一直在發，','卻一直沒成長？','先看最近 5 支。'],'先不用急著再發一支。回答三題，看看下一支要調哪裡。卡住了，我幫你一起看。')}
for k,(t,l) in V.items():
    h=must(src,DEF_T,f'<span class="hero-title-line">{t[0]}</span><span class="hero-title-line">{t[1]}</span><span class="hero-title-line hl">{t[2]}</span>')
    h=must(h,DEF_L,f'<p class="lead" id="heroLead">{l}</p>')
    if k=='idea':
        h=must(h,'<p class="d-link" id="dlink">還沒有方向？<a href="../2027/">先做我的 2027 夢想板</a></p>','<p id="dlink" style="margin:22px 0 0"><a class="btn" href="../2027/">先做我的 2027 夢想板</a></p>')
    if k=='grow':
        h=must(h,'<section class="why daily3" id="daily3">',CHECK+'<section class="why daily3" id="daily3">')
        i=h.rindex('</body>') if '</body>' in h else len(h); h=h[:i]+JS+h[i:]
    h=prefix(h,'../')
    h=h.replace('<head>','<head><meta name="robots" content="noindex">',1)
    os.makedirs(f'checkup/{k}',exist_ok=True); open(f'checkup/{k}/index.html','w',encoding='utf-8').write(h)

# main page variant
src=open('index.html',encoding='utf-8').read()
h=must(src,'<p class="lead" id="heroLead">今晚睡覺前，開一個全新的 IG 帳號，封鎖所有認識的人。<br>明天開始，拍 4–7 秒的生活碎片。</p>',
 '<p class="lead" id="heroLead">想建一整套內容系統？<br>從定位、內容、私訊怎麼接，到做出自己的產品，一條完整的路徑，不用再東拼西湊。</p>')
h=must(h,'<p class="lead hero-next" id="heroNext">這是第一步。<br>後面的路，我幫你排好了。</p>','<p class="lead hero-next" id="heroNext">一條完整的路，<br>有人陪你一步一步走。</p>')
h=must(h,"f.src='2027/index.html#in'","f.src='../2027/index.html#in'")
h=prefix(h,'../')
h=h.replace('<head>','<head><meta name="robots" content="noindex">',1)
os.makedirs('system',exist_ok=True); open('system/index.html','w',encoding='utf-8').write(h)
print('built: checkup/idea, checkup/grow, system')
