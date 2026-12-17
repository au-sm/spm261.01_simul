"""
Shared top nav bar injected into every SM Owners League page (Dashboard,
Rulebook, Sponsorship Marketplace, Match Engine Walkthrough) so the four
separately-hosted pages read as one connected site instead of four
unrelated links.

SINGLE SOURCE OF TRUTH for the live URLs: update PAGES here and every
page picks up the new links next time it's regenerated (Dashboard,
Rulebook, Sponsorship Marketplace all import this; classroom-demo/index.html
has no generator script, so its copy has to be hand-edited to match if a
URL ever changes -- see that file's own <!-- SITE_NAV --> comment).

Uses each page's own --ink/--paper/--accent CSS custom properties
(already identical across all four pages, dark-mode included) rather
than hardcoded colors, so the bar automatically matches whichever
page it's dropped into, light or dark.
"""

GH_BASE = "https://au-sm.github.io/spm261.01_simul"

PAGES = [
    ("home", "Home", f"{GH_BASE}/"),
    ("dashboard", "Dashboard", f"{GH_BASE}/dashboard/"),
    ("coach", "AI Coach", f"{GH_BASE}/coach/"),
    ("negotiate", "AI Sponsor Rep", f"{GH_BASE}/negotiate/"),
    ("tvrep", "AI TV Rep", f"{GH_BASE}/tv-rep/"),
    ("draftboard", "Draft Board", f"{GH_BASE}/draftboard/"),
    ("scoreboard", "Scoreboard", f"{GH_BASE}/scoreboard/"),
    ("schedule", "Schedule", f"{GH_BASE}/schedule/"),
    ("scouting", "Scouting Report", f"{GH_BASE}/scouting/"),
    ("playerstats", "Player Stats", f"{GH_BASE}/player-stats/"),
    ("budget", "Budget Dashboard", f"{GH_BASE}/budget/"),
    ("health", "Player Health Hub", f"{GH_BASE}/health/"),
    ("rulebook", "Rulebook", f"{GH_BASE}/rulebook/"),
    ("sponsorship", "Sponsorship Marketplace", f"{GH_BASE}/sponsorship/"),
    ("trade", "Trade Center", f"{GH_BASE}/trade/"),
    ("tv", "TV Rights Marketplace", f"{GH_BASE}/tv/"),
    ("attendance", "Attendance &amp; Ticket Sales", f"{GH_BASE}/attendance/"),
    ("walkthrough", "Match Engine Walkthrough", f"{GH_BASE}/walkthrough/"),
    ("replay", "Matchday Replay", f"{GH_BASE}/matchday-replay/"),
]

NAV_CSS = '''
/* explicit overrides throughout -- some host pages already style bare
   nav{} / nav a{} for their own in-page section nav, so .sm-nav can't
   rely on defaults not leaking in from those lower-specificity rules */
.sm-nav{position:sticky;top:0;z-index:100;background:var(--ink);display:flex;flex-direction:row;
  align-items:center;flex-wrap:wrap;gap:clamp(10px,2vw,28px);padding:10px clamp(14px,4vw,32px);
  font-family:"IBM Plex Mono",ui-monospace,monospace;font-size:12.5px;
  border:none;box-shadow:0 2px 8px rgba(0,0,0,.18);}
.sm-nav .sm-brand{color:var(--paper);font-weight:600;letter-spacing:.04em;margin-right:auto;white-space:nowrap;}
.sm-nav a{color:color-mix(in srgb, var(--paper) 65%, transparent);text-decoration:none;letter-spacing:.02em;
  padding:3px 0;border-bottom:2px solid transparent;white-space:nowrap;font-size:12.5px;}
.sm-nav a:hover{color:var(--paper);}
.sm-nav a.active{color:var(--accent);border-bottom-color:var(--accent);}
'''


# every link (menu + page content, incl. links added later) opens in a new tab
NEWTAB_JS = r'''<script>/* every link opens in a new tab so students never lose unsaved work */(function(){function f(r){(r||document).querySelectorAll('a[href]').forEach(function(a){var h=a.getAttribute('href')||'';if(h.charAt(0)==='#'||/^(javascript|mailto|tel):/i.test(h)||a.hasAttribute('download'))return;a.target='_blank';a.rel='noopener'})}f();if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',function(){f()});new MutationObserver(function(){f()}).observe(document.documentElement,{childList:true,subtree:true})})();</script>'''


# unsent form entries survive reload/close (PIN fields never stored); cleared after a successful submit
DRAFTS_JS = r'''<script>/* form drafts: unsent entries survive reload/close (PINs are never stored) */(function(){try{var K='spm-draft:'+location.pathname,W=7*864e5,S={},touched=new WeakSet(),t0=Date.now(),restoring=false;try{S=JSON.parse(localStorage.getItem(K)||'{}')}catch(e){}if(S._t&&Date.now()-S._t>W)S={};delete S._t;
function ok(el){var ty=(el.type||'').toLowerCase();if(/^(password|hidden|file|submit|button|reset|image)$/.test(ty))return false;if(/pin|password/i.test((el.id||'')+' '+(el.name||'')+' '+(el.className||'')))return false;return true}
function key(el){if(el.id)return '#'+el.id;var p=el.parentElement;while(p&&!p.id)p=p.parentElement;var root=p||document.body,tag=el.tagName.toLowerCase(),sel=tag+(el.name?'[name="'+el.name+'"]':'')+(el.className?'.'+String(el.className).trim().split(/\s+/)[0]:''),list=[].slice.call(root.querySelectorAll(sel));return (p?'#'+p.id:'body')+'>'+sel+'@'+list.indexOf(el)}
function get(el){return el.type==='checkbox'||el.type==='radio'?(el.checked?'1':'0'):el.value}
function save(){var o={_t:Date.now()},n=0;for(var k in S){o[k]=S[k];n++}try{if(n)localStorage.setItem(K,JSON.stringify(o));else localStorage.removeItem(K)}catch(e){}}
var tm;function later(){clearTimeout(tm);tm=setTimeout(save,300)}
document.addEventListener('input',rec,true);document.addEventListener('change',rec,true);
function rec(e){var el=e.target;if(restoring||!el||!/^(INPUT|SELECT|TEXTAREA)$/.test(el.tagName)||!ok(el))return;touched.add(el);S[key(el)]=get(el);later()}
var shown=false;function restore(){if(Date.now()-t0>20000)return;[].slice.call(document.querySelectorAll('input,select,textarea')).forEach(function(el){if(!ok(el)||touched.has(el))return;var k=key(el);if(!(k in S))return;var v=S[k];if(get(el)===v)return;if(el.tagName==='SELECT'&&![].some.call(el.options,function(o){return o.value===v}))return;if(el.type==='checkbox'||el.type==='radio')el.checked=v==='1';else el.value=v;restoring=true;try{el.dispatchEvent(new Event('input',{bubbles:true}));el.dispatchEvent(new Event('change',{bubbles:true}))}finally{restoring=false}if(!shown){shown=true;note()}})}
function note(){if(!document.body){return setTimeout(note,200)}var d=document.createElement('div');d.textContent='Your unsent entries were restored.';d.style.cssText='position:fixed;left:50%;bottom:18px;transform:translateX(-50%);background:#1b1b1b;color:#fff;padding:9px 16px;border-radius:8px;font:14px system-ui,sans-serif;z-index:9999;box-shadow:0 4px 14px rgba(0,0,0,.25)';document.body.appendChild(d);setTimeout(function(){d.remove()},4500)}
function sent(m){var box=m.closest('form,.sub-card,section,article')||document.body;[].slice.call(box.querySelectorAll('input,select,textarea')).forEach(function(el){delete S[key(el)]});save()}
var pend;function tick(){clearTimeout(pend);pend=setTimeout(restore,120)}
new MutationObserver(function(ms){ms.forEach(function(m){if(m.type==='attributes'&&m.target.classList&&m.target.classList.contains('ok')&&m.target.classList.contains('sub-msg'))sent(m.target)});tick()}).observe(document.documentElement,{childList:true,subtree:true,attributes:true,attributeFilter:['class']});
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',tick);else tick();addEventListener('load',tick)}catch(e){}})();</script>'''


def render_nav(active_key):
    parts = []
    for key, label, url in PAGES:
        cls = ' class="active"' if key == active_key else ""
        parts.append(f'<a href="{url}" target="_blank" rel="noopener"{cls}>{label}</a>')
    links = "\n    ".join(parts)
    return f'''<nav class="sm-nav">
    <span class="sm-brand">SPM261.01 SOCCER LEAGUE</span>
    {links}
  </nav>''' + NEWTAB_JS + DRAFTS_JS
