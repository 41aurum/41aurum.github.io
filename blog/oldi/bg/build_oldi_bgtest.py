# 올디콜라 /5 → 비공개 시험 글 본문: 본문은 /5 그대로(백업 + 11-30 자기소개 문단), 배경만 3판 결 청회색(#8C9CB8)으로.
import re, pathlib, html as H
SRC='/home/claude/oldi_bg/body5_base.html'
CDN='https://41aurum.github.io/blog/oldi/bg/'
b=open(SRC,encoding='utf-8').read()
P='html:not(#z1):not(#z2):not(#z3)'
css=f'''<style>/*oldibg1130*/
{P}:has(.ag-c-oldie),{P} body:has(.ag-c-oldie),{P} #wrap:has(.ag-c-oldie),{P} .wrap-right:has(.ag-c-oldie){{background-color:#8C9CB8!important;background-image:url({CDN}ob_1440.webp)!important;background-image:image-set(url({CDN}ob_1440.webp) 1x,url({CDN}ob_2200.webp) 2x)!important;background-size:1314px auto!important;background-repeat:repeat!important;background-position:center top!important}}
@media (max-width:767px){{{P}:has(.ag-c-oldie),{P} body:has(.ag-c-oldie),{P} #wrap:has(.ag-c-oldie),{P} .wrap-right:has(.ag-c-oldie){{background-size:1004px auto!important;background-image:url({CDN}ob_2200.webp)!important}}}}
{P} body #container:has(.ag-c-oldie),{P} body .main:has(.ag-c-oldie),{P} body .area-main:has(.ag-c-oldie),{P} body .area-view:has(.ag-c-oldie),{P} body .article-view:has(.ag-c-oldie),{P} body #mainContent:has(.ag-c-oldie),{P} body .main-content:has(.ag-c-oldie){{background:transparent!important}}
{P} body .ag-c-oldie.ag-c-oldie.ag-c-oldie{{background-color:rgba(255,255,255,.88)!important;background-image:none!important}}
@media (min-width:768px){{{P} body .ag-c-oldie .ag-toc.ag-toc{{background:rgba(255,255,255,.88)!important;padding:12px 10px!important;border-radius:6px!important}}}}
{P} body #mainContent:has(.ag-c-oldie)>.blogview_tit,{P} body #mainContent:has(.ag-c-oldie)>.blogview_info{{background-color:rgba(255,255,255,.88)!important}}
</style>'''
js="<script>/*oldibg1130js*/(function(){function fx(){var a=document.querySelector('.ag-c-oldie');if(a){a.style.setProperty('background-color','rgba(255,255,255,.88)','important');}}fx();document.addEventListener('DOMContentLoaded',fx);window.addEventListener('load',function(){fx();setTimeout(fx,600);setTimeout(fx,2000);});})();</script>"
t=b.rstrip(); assert t.endswith('</div>')
out=t[:-6]+css+'\n'+js+'\n</div>'
pathlib.Path('/home/claude/41aurum.github.io/blog/oldi/bg/oldi_body_ko_bgtest.html').write_text(out,encoding='utf-8')
def stat(s):
    x=re.sub(r'<style.*?</style>|<script.*?</script>|<!--.*?-->','',s,flags=re.S); pl=H.unescape(re.sub('<[^>]+>','',x))
    return len(re.sub(r'\s','',pl)), len(re.findall(r'<img',x)), len(re.findall(r'<a\s',x))
print('base',stat(b),'out',stat(out))
