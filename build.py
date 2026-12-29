import json,shutil,os,re
from pathlib import Path
from html import escape as e
from urllib.parse import quote
D=Path('dist'); shutil.rmtree(D,ignore_errors=True); D.mkdir()
for d in ['assets','Trabajos','Logos']:
    if Path(d).exists(): shutil.copytree(d,D/d)
P=json.load(open('content/projects.json',encoding='utf-8'))
NAV=[('Work','#work'),('Playground','playground/'),('About','about/'),('Contact','contact/')]
def media(src,R,alt,extra='controls'):
    u=R+quote(src.lstrip('/'))
    return f'<video src="{u}" {extra} playsinline></video>' if src.lower().endswith('.mp4') else f'<img src="{u}" alt="{e(alt)}" loading="lazy">'
def tr(tag,p,k):
    es=p.get(k+'_es'); en=p.get(k) or ''
    a=f' data-en="{e(en)}"' if es else ''
    return f'<{tag}{a}>{e(es or en)}</{tag}>'
def shots(p,R):
    m=[media(x,R,p['title'],'muted loop autoplay controls') for x in p.get('gallery') or [p['cover']]]
    if p['section']=='work' and p.get('rows'):
        out=''; i=0
        for size in p['rows']: out+=f'<div class="row">{"".join(m[i:i+size])}</div>'; i+=size
        return out+''.join(m[i:])
    if p.get('rows'):
        out=''; i=0
        for n,size in enumerate(p['rows']):
            g=m[i:i+size]; i+=size
            out+=f'<div class="full">{"".join(g)}</div>' if g[0].startswith('<video') else f'<div class="row">{"".join(g)}</div>'
            if n==0 and p.get('mid_es'): out+=f'<p class="mid" data-en="{e(p.get("mid_en") or p["mid_es"])}">{e(p["mid_es"])}</p>'
        return out
    if p.get('layout')=='pairs':
        out=''; row=[]
        for x in m+['']:
            if x.startswith('<img'): row.append(x)
            if row and (len(row)==2 or not x.startswith('<img')): out+=f'<div class="duo">{"".join(row)}</div>'; row=[]
            if x.startswith('<video'): out+=x
        return out
    if p['section']!='playground' or len(m)<3: return ''.join(m)
    slides=''.join(f'<div class="slide">{x}</div>' for x in m[2:])
    return f'<div class="duo">{"".join(m[:2])}</div><div class="carousel"><div class="track">{slides}</div><button class="prev" aria-label="Previous">‹</button><button class="next" aria-label="Next">›</button><p class="count"></p></div>'
def youtube(url,title):
    m=re.search(r'(?:youtu\.be/|[?&]v=|/shorts/|/embed/|/live/)([\w-]{11})',url or '')
    if not m: print('Enlace de YouTube no reconocido:',url); return ''
    return f'<iframe src="https://www.youtube-nocookie.com/embed/{m.group(1)}" title="{e(title)}" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>'
def page(path,title,body,R,foot=True):
    nav=''.join(f'<li><a href="{(R or "./")+h}">{n}</a></li>' for n,h in NAV)
    f=D/path/'index.html'; f.parent.mkdir(parents=True,exist_ok=True)
    f.write_text(f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>{e(title)}</title>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@300;400;500;600;700&family=Barlow+Condensed:wght@600;700&display=swap" rel="stylesheet"><link rel="stylesheet" href="{R}assets/site.css"></head><body id="top">
<nav><span class="nav-logo">Gonzalo Armisén</span><ul>{nav}</ul><div class="nav-end"><a href="https://www.behance.net/gonzaloarmisen" target="_blank" rel="noopener" aria-label="Behance" title="Behance"><svg viewBox="0 0 24 24" width="20" height="20" fill="currentColor" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="2"><path d="M2.5 4H7a4 4 0 010 8H2.5zM2.5 12h5a4 4 0 010 8h-5zM12.5 15.5h9a4.5 4.5 0 10-1.4 3.3M14 6.5h6"/></g></svg></a><a href="https://www.linkedin.com/in/gonzaloarmisen" target="_blank" rel="noopener" aria-label="LinkedIn" title="LinkedIn"><svg viewBox="0 0 24 24" width="20" height="20" fill="currentColor" aria-hidden="true"><path d="M3 9h4v12H3zM5 2.8a2.3 2.3 0 110 4.6 2.3 2.3 0 010-4.6zM10 9h3.8v1.7c.6-1 2-2 3.900-2 3.3 0 4.300 2 4.300 5.200V21h-4v-6.300c0-1.6-.3-2.8-1.9-2.800-1.700 0-2.100 1.300-2.100 2.900V21h-4z"/></svg></a><a href="https://www.instagram.com/g.armisenporfolio" target="_blank" rel="noopener" aria-label="Instagram" title="Instagram"><svg viewBox="0 0 24 24" width="20" height="20" fill="currentColor" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/></g><circle cx="17.3" cy="6.7" r="1.3"/></svg></a><div class="lang-switcher"><button class="lang-btn" data-lang="es">ES</button><button class="lang-btn" data-lang="en">EN</button></div></div></nav>
<main>{body}</main><a class="up" href="#top" aria-label="Back to top">↑</a>{'<footer>2027 - Gonzalo Armisén</footer>' if foot else ''}<script src="{R}assets/site.js"></script></body></html>''',encoding='utf-8')
def grid(sec,R,minimum=0):
    t=[f'<a class="tile" href="{R}work/{p["slug"]}/">{media(p["cover"],R,p["title"],"muted loop autoplay")}<span>{tr("strong",p,"title")}<em>{e(" - ".join(str(p[k]) for k in ("company","year") if p.get(k)))}</em>{tr("small",p,"role")}</span></a>' for p in P if p['section']==sec]
    return '<div class="grid">'+''.join(t)+'<div class="tile empty"><b data-en="Coming soon">Próximamente</b></div>'*max(0,minimum-len(t))+'</div>'
brands=re.search(r'<section class="brands">.*?</section>',open('content/pages/about.html',encoding='utf-8').read(),re.S).group(0)
page('','Gonzalo Armisén — Portfolio','<div class="home-hero"><h1>Industrial Designer specialized in sportswear, apparel development and creative direction.</h1><a href="#work" class="down" aria-label="View projects"><svg viewBox="0 0 44 24" width="44" height="24" fill="none" stroke="currentColor" stroke-width="1" aria-hidden="true"><path d="M1 1l21 21L43 1"/></svg></a></div><div id="work">'+grid('work','',9)+'</div>'+brands,'',True)
page('playground','Playground — Gonzalo Armisén','<section class="play-head"><h2 class="section-title">Playground</h2><p data-en="Some of the projects I make as a hobby, to experiment with new tools.">Algunos trabajos que hago por hobby para experimentar con nuevas herramientas.</p></section>'+grid('playground','../'),'../')
for n,h in NAV[2:]:
    k=h.strip('/'); body=open(f'content/pages/{k}.html',encoding='utf-8').read()
    body=re.sub(r'src="(?!https?:|data:)([^"]+)"',r'src="../\1"',body)
    page(k,n+' — Gonzalo Armisén',body,'../')
for p in P:
    R='../../'
    b=f'<article class="project{(" play big" if p.get("big") else " play") if p["section"]=="playground" else ""}" data-color="{e(p.get("color") or "")}" data-fallback="{e(p.get("fallback") or "")}"><header>{tr("h1",p,"title")}<p class="meta">{e(" - ".join(str(p[k]) for k in ("company","year") if p.get(k)))}<br>{tr("span",p,"role")}</p>'
    if p.get('desc_es'): b+=f'<p data-en="{e(p.get("desc_en") or p["desc_es"])}">{e(p["desc_es"])}</p>'
    b+='</header><div class="media">'+shots(p,R)+''.join(youtube(u,p['title']) for u in p.get('youtube') or [])+'</div>'
    for f,t,en in [('process','Proceso de diseño','Design process'),('technical','Desarrollo técnico','Technical development'),('results','Resultados','Results')]:
        if p.get(f): b+=f'<div class="text"><h2 data-en="{en}">{t}</h2><p>{e(p[f])}</p></div>'
    more=[q for q in P if q['section']==p['section'] and q is not p]
    n=next((x for x,q in enumerate(P) if q is p),0)%max(len(more),1); more=(more[n:]+more[:n])[:3]
    b+='<h2 class="more" data-en="You may also like">También te puede interesar</h2><div class="grid">'+''.join(f'<a class="tile" href="{R}work/{q["slug"]}/">{media(q["cover"],R,q["title"],"muted loop autoplay")}<span>{tr("strong",q,"title")}</span></a>' for q in more)+'</div></article>'
    page('work/'+p['slug'],p['title']+' — Gonzalo Armisén',b,R)
print(len(P),'proyectos')
