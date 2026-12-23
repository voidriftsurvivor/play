"""Makes the app's copy of Tower Turmoil from the website's copy: no prices, no test mode, everything packed inside."""
import pathlib, shutil
here = pathlib.Path(__file__).parent; web = here.parent / 'tower-turmoil'; out = here / 'app/src/main/assets/game'
s = (web / 'index.html').read_text(encoding='utf-8')
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, f'expected {n}, found {s.count(a)}: {a[:90]}'
    s = s.replace(a, b)
def cut(start, end):                    # removes from start up to end
    global s
    assert s.count(start) == 1, start[:90]
    i = s.index(start); s = s[:i] + s[s.index(end, i):]
# The font comes with the app
rep('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Lilita+One&display=swap">', '<style>@font-face{font-family:"Lilita One";src:url(lilita.ttf)}</style>')
# Nothing is for sale yet
cut("    ${owned.starter ? '' : `<div class=\"deal\">", '    <h2>Free gems</h2>')
cut('    <h2>Passes</h2>', '    <h2>Tower skins</h2>')
cut('    <h2>Get gems</h2>', '`;\n  drawSkins();')
rep("${Object.entries(SKINS).map(([id, k]) => skin(id, k)).join('')}", "${Object.entries(SKINS).filter(([id, k]) => k.season || owned.skins.includes(id)).map(([id, k]) => skin(id, k)).join('')}")
rep("""${hasSeason() ? '' : '<button class="wide gold" data-do="real" data-id="season">Get pass $4.99</button>'}""", '')
rep("[['$1.99', () => buyReal('starter')], ['Maybe later']]", "[['OK']]")
rep("const siegeOpen = () => cleared >= SIEGE.opens || siege.seen || owned.test;", "owned.test = false;\nconst siegeOpen = () => cleared >= SIEGE.opens || siege.seen;")
rep("if (e.target.id !== 'shop-title' || ++shopTaps < 5) return;", 'return;')
rep('<p>Test ad</p>', '<p>No ad today!</p>'); rep('<p>A real ad will play here in the Google Play version.</p>', "<p>Ads aren't switched on in this version. Your reward is on its way.</p>")
# Google wants the privacy policy inside the app too
rep('<div class="pair"><button class="big plain" id="replay">', '<p class="small"><a href="https://voidriftsurvivor.github.io/play/tower-turmoil/privacy.html">Privacy policy</a> &nbsp; <a href="https://voidriftsurvivor.github.io/play/tower-turmoil/delete-data.html">Delete my data</a></p>\n<div class="pair"><button class="big plain" id="replay">')
# The phone's back button
rep('window.claude?.hot?.snapshot', """window.appBack = () => {
  if (!$('ad').hidden || loading) return true;
  if (!$('help').hidden) { $('help').hidden = true; return true; }
  if (!$('pop').hidden) return true;
  if (screen_ === 'battle') { if (!S.over && !paused) $('pause').click(); return true; }
  if (screen_ === 'siege' && siegeView !== 'main') { siegeAction('back'); return true; }
  if (screen_ !== 'home') { document.querySelector('#nav [data-go=home]').click(); return true; }
  return false;
};
window.claude?.hot?.snapshot""")
if out.exists(): shutil.rmtree(out)
(out / 'music').mkdir(parents=True)
(out / 'index.html').write_text(s, encoding='utf-8')
for f in ('home.mp3', 'battle.mp3'): shutil.copy(web / 'music' / f, out / 'music' / f)
shutil.copy(here / 'lilita.ttf', out / 'lilita.ttf')
print('App copy ready:', len(s), 'characters')
