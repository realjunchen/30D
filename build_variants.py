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

# challenge page variants
src=open('checkup/index.html',encoding='utf-8').read()
DEF_T='<span class="hero-title-line">不知道拍什麼，</span><span class="hero-title-line">或是一直在發，</span><span class="hero-title-line hl">卻一直沒成長。</span>'
DEF_L='<p class="lead" id="heroLead">兩種卡法，缺的都是同一個：一個每天照著做、做完看懂回應再調整的方向。這個挑戰，我陪你從 4–7 秒的生活碎片開始。</p>'
V={'idea':(['還不知道拍什麼？','先不用想定位，','從生活碎片開始。'],'喝咖啡、走路、窗外，4 到 7 秒就是一支。啟動包給你素材清單和拍法資料庫，每天都有東西拍。拍了，方向才會慢慢清楚。'),
   'grow':(['一直在發，','卻一直沒成長？','問題通常不在努力。'],'很多人發了很多支，卻看不懂哪一支被推出去、為什麼。這個挑戰，帶你用 4–7 秒短片重新開始，看懂洞察報告，卡住了我幫你看哪裡要調。')}
for k,(t,l) in V.items():
    h=must(src,DEF_T,f'<span class="hero-title-line">{t[0]}</span><span class="hero-title-line">{t[1]}</span><span class="hero-title-line hl">{t[2]}</span>')
    h=must(h,DEF_L,f'<p class="lead" id="heroLead">{l}</p>')
    h=prefix(h,'../')
    h=h.replace('<head>','<head><meta name="robots" content="noindex">',1)
    os.makedirs(f'checkup/{k}',exist_ok=True); open(f'checkup/{k}/index.html','w',encoding='utf-8').write(h)

# main page variant
src=open('index.html',encoding='utf-8').read()
h=must(src,'<p class="lead" id="heroLead">今晚睡覺前，開一個全新的 IG 帳號，封鎖所有認識的人。<br>明天開始，拍 4–7 秒的生活碎片。</p>',
 '<p class="lead" id="heroLead">想建一整套內容系統？<br>從定位、內容、私訊怎麼接，到做出自己的產品，一條完整的路徑，不用再東拼西湊。</p>')
h=must(h,'<p class="lead hero-next" id="heroNext">這是第一步。<br>後面的路，我幫你排好了。</p>','<p class="lead hero-next" id="heroNext">四個階段，<br>你在哪一段，就從哪一段開始。</p>')
h=prefix(h,'../')
h=h.replace('<head>','<head><meta name="robots" content="noindex">',1)
os.makedirs('system',exist_ok=True); open('system/index.html','w',encoding='utf-8').write(h)
print('built: checkup/idea, checkup/grow, system')
