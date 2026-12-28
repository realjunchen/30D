#!/usr/bin/env python3
"""ManyChat 三個按鈕頁，由新版 index.html 與 checkup/index.html 產生。改完那兩頁後執行：
   python3 build_variants.py
checkup/idea/  不知道拍什麼 → 先做夢想板
checkup/grow/  一直發沒結果 → 三題自我檢查
system/        想建整套系統 → 新主頁內容＋自己的開頭"""
import re, os

def between(h, a, b, new):
    assert h.count(a) == 1, (h.count(a), a)
    i = h.index(a); j = h.index(b, i)
    return h[:i] + new + h[j:]
def one(h, a, b):
    assert h.count(a) == 1, (h.count(a), a[:70]); return h.replace(a, b)
def prefix(h):
    def fix(m):
        if re.match(r'(https?:|mailto:|tel:|data:|#|/|$)', m[3]): return m[0]
        return f'{m[1]}={m[2]}../{m[3]}{m[2]}'
    return re.sub(r'\b(src|href|poster)=(["\'])([^"\']*)\2', fix, h)
def k(*p): return ''.join(f'<span class="k">{x}</span>' for x in p)
def rows(r): return ''.join(f'<li><span>{a}</span>{b}</li>' for a, b in r)
def head(h, title, desc):
    h = re.sub(r'<title>.*?</title>', f'<title>{title}｜生活製片廠</title>', h, count=1)
    h = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', h, count=1)
    h = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{title}｜生活製片廠">', h, count=1)
    h = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{desc}">', h, count=1)
    return h.replace('<head>', '<head><meta name="robots" content="noindex">', 1)
def write(d, h):
    os.makedirs(d, exist_ok=True); open(d + '/index.html', 'w', encoding='utf-8').write(h)
def hero(h, label, booktitle, items, h1, lead, act):
    h = re.sub(r'(<div class="book" role="img" aria-label=")[^"]*', lambda m: m[1] + label, h, count=1)
    h = between(h, '<div class="pg r">', '<div class="t w">', f'<div class="pg r"><b>{booktitle}</b><ol>{rows(items)}</ol></div></div>\n')
    i = h.index('<div class="t w">'); j = h.index('</div></div>', i)
    return h[:i] + f'<div class="t w"><h1>{k(*h1)}</h1><p>{k(*lead)}</p>{act}' + h[j:]

C = open('checkup/index.html', encoding='utf-8').read()

# ---- 不知道拍什麼 ----
h = hero(C, '打開的計畫本，左頁是生活片段，右頁是一天裡可以拍的東西', '今天拍什麼',
    [('早上', '買杯咖啡'), ('路上', '窗外的風景'), ('工作', '打開電腦'), ('卡住', '哪裡沒做好'), ('晚上', '今天做到哪')],
    ['不知道拍什麼？', '你的目標就是主題。'],
    ['先寫下你想過的生活，', '再拍你正在做的事。'],
    '<a class="btn" href="../2027/">先做我的 2027 夢想板</a><p class="safe"><span class="k">已經想好了？</span><a href="#start">直接加入挑戰</a></p>')
write('checkup/idea', prefix(head(h, '不知道拍什麼？你的目標就是主題', '先寫下你想過的生活，再拍你正在做的事。4 到 7 秒，就是一支。')))

# ---- 一直發沒結果 ----
h = hero(C, '打開的計畫本，左頁是最近發的影片，右頁是要檢查的事', '最近 5 支',
    [('打開', '自己的帳號'), ('第一題', '講給誰聽'), ('第二題', '哪支最好'), ('第三題', '看完做什麼'), ('下一支', '只改一個地方')],
    ['一直在發，', '卻一直沒成長？'],
    ['先不用急著再發一支。', '打開最近 5 支，回答三題。'],
    '<a class="btn" href="#check">開始檢查</a><p class="safe">一分鐘，看到下一支要調哪裡</p>')
CHECK = '''<style>
.chk{background:var(--sand)}.chk .w{display:grid;gap:30px}.chk fieldset{border:0;border-top:1px solid var(--line);margin:0;padding:22px 0 0}.chk legend{float:left;width:100%;font-weight:900;font-size:20px;line-height:1.5;margin-bottom:14px}.chk legend+*{clear:both}
.yn{display:grid;grid-template-columns:1fr 1fr;gap:10px;max-width:440px}.yn button{min-height:52px;border:1px solid var(--line);background:var(--navy);border-radius:4px;font-weight:700}.yn [aria-pressed=true]{background:var(--green);border-color:var(--green);color:var(--navy)}
.res{background:var(--pale);padding:26px 22px;display:grid;gap:14px}.res h3{margin:0;font:700 clamp(25px,6.8vw,34px)/1.4 var(--serif);color:var(--green)}
</style>
<section class="chk" id="check"><div class="w"><h2>'''+k('打開最近 5 支，','回答三題。')+'''</h2>
<fieldset><legend>這 5 支，是講給同一種人聽的嗎？</legend><div class="yn"><button type="button">是</button><button type="button">不確定</button></div></fieldset>
<fieldset><legend><span class="k">反應最好的那支，</span><span class="k">你有再拍一支類似的嗎？</span></legend><div class="yn"><button type="button">有</button><button type="button">還沒有</button></div></fieldset>
<fieldset><legend>看完的人，知道下一步可以做什麼嗎？</legend><div class="yn"><button type="button">知道</button><button type="button">不確定</button></div></fieldset>
<div class="res" id="res" role="status" hidden><p>你的下一支，先調這裡</p><h3 id="rh"></h3><p id="rp"></p><a class="btn" href="#start">帶著這 5 支，跟我一起看</a><p class="n">還想重新定方向？<a href="../2027/">先做 2027 夢想板</a></p></div></div></section>
'''
STEPS = '''<section class="how"><div class="w"><div class="top"><h2>'''+k('不用一次全改，','每次只調一個地方。')+'''</h2></div>
<ol class="steps"><li><strong>一起看</strong><div><b>一對一 90 分鐘</b><span>我直接看你的帳號，找出現在最該先調的地方。</span></div></li><li><strong>重新拍</strong><div><b>每天 4–7 秒</b><span>拍自己的生活，剪片交給 AI，把力氣留給內容。</span></div></li><li><strong>再調整</strong><div><b>看反應，改一個地方</b><span>卡住就在社群問。你做了，我們一起看。</span></div></li></ol></div></section>
'''
h = between(h, '<section class="how">', '<section class="pub">', CHECK + STEPS)
h = one(h, '<dt>「我不知道要拍什麼。」</dt><dd>一對一 90 分鐘，我直接看你的帳號。你帶著問題來，帶著第一支要拍的內容走。</dd>',
           '<dt>「發了很多，不知道哪裡要調。」</dt><dd>一對一 90 分鐘，我直接看你的帳號。你帶著最近的作品來，帶著下一支要拍的內容走。</dd>')
h = one(h, '<li>一直想開始，只是不知道從哪裡下手</li>', '<li>一直很努力在發，只是不知道哪裡要調</li>')
JS = '''{
const Q=[...document.querySelectorAll('.chk fieldset')],A=[null,null,null],R=[['先選一種人','下一支，只講給他一個人聽。想一個你真的認識的人，用平常跟他講話的方式說。'],['把最好的那支，再拍一次','主題不變，換一個場景或換一個開頭。先確認大家喜歡的是什麼。'],['結尾多留一句話','告訴看完的人可以做什麼：留言一個字、存起來，或追蹤看下一集。一支只放一個。'],['方向對了，繼續發','三題你都答得出來。接下來帶著數據，一起看哪一支值得放大。']];
Q.forEach((f,i)=>f.querySelectorAll('button').forEach((b,j)=>{b.setAttribute('aria-pressed',false);b.onclick=()=>{A[i]=j;f.querySelectorAll('button').forEach((x,n)=>x.setAttribute('aria-pressed',n===j));if(A.includes(null)){Q[A.indexOf(null)].scrollIntoView({block:'center'});return}const r=R[A.includes(1)?A.indexOf(1):3],e=document.getElementById('res');document.getElementById('rh').textContent=r[0];document.getElementById('rp').textContent=r[1];e.hidden=false;e.scrollIntoView({block:'center'})}}));
}
</script></body>'''
i = h.rindex('</script>'); h = h[:i] + JS + h[h.index('</body>', i) + 7:]
write('checkup/grow', prefix(head(h, '一直在發，卻一直沒成長？', '打開最近 5 支，回答三題，看到下一支要調哪裡。')))

# ---- 想建整套系統 ----
h = open('index.html', encoding='utf-8').read()
h = hero(h, '打開的計畫本，左頁是想過的生活，右頁是完整路徑的五個階段', '完整路徑',
    [('起點', '知道先做什麼'), ('啟動', '找到主題'), ('成長', '穩定做內容'), ('系統化', '自動接住人'), ('進化', '賣自己的商品')],
    ['不用再東拼西湊，', '一條路做到底。'],
    ['從定位、內容、自動回覆，', '到做出自己的商品。'],
    '<a class="btn" href="#how">看進來之後怎麼開始</a><p class="safe"><span class="k">還沒想清楚？</span><button class="lnk" data-open>先做我的 2027 計畫</button></p>')
h = one(h, '.book{margin', '.lnk{border:0;background:none;padding:0;font:inherit;color:inherit;text-decoration:underline;min-height:44px}\n.book{margin')
h = one(h, "f.src='2027/index.html#in'", "f.src='../2027/index.html#in'")
write('system', prefix(head(h, '一條完整的路，做到底', '從定位、內容、自動回覆，到做出自己的商品，一條完整的路。')))
print('built: checkup/idea, checkup/grow, system')
