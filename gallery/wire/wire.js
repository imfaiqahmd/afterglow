(function(){
var root=document.getElementById('design');if(!root)return;
var SW=['#fbbf24','#ff8a3d','#ff6b57','#2fd08a','#a78bfa','#6f8cff'];
/* ---------- reasoning ---------- */
var R={
map:{n:'Full-bleed map',ux:{w:'The map is the product, so it fills the whole screen. There is no landing page and no sign-up wall: a visitor sees real lights within a second and understands the idea without reading.',p:['Content first','Zero friction']},ui:{w:'Near-black map tiles (#07070A) turn the world into a night sky. Every memory becomes a light that glows against it, and the dark keeps the mood quiet and respectful instead of bright and busy.',tk:[['#07070a','Night #07070A']]}},
logo:{n:'Logo',ux:{w:'Top-left is where people look first and expect a brand. It stays small so the map remains the hero, and tapping it can always bring you back home.',p:['Convention','Visual hierarchy']},ui:{w:'The wordmark is Inter 600 in warm white with "glow" in gold, so the brand colour appears once, at rest, in the corner. The ring mark echoes the comet-ring logo used on the cards and posters.',tk:[['#f4f1e8','Ink #F4F1E8'],['#fbbf24','Gold #FBBF24']],f:'Inter 600'}},
tools:{n:'Utility toolbar',ux:{w:'Rarely used actions live together, top-right, away from the main flow: language (EN/DE), light/dark, reset view and "create your own memory circle". Icons only, because they are familiar and take little space.',p:['Progressive disclosure','Grouping']},ui:{w:'Round ghost buttons with a glass fill and a hairline border sit on the map without competing with it. They stay neutral; gold appears only on hover or when active, so gold keeps meaning "the main action".',tk:[['#18181e','Glass fill'],['#ffffff','Hairline 10%']]}},
search:{n:'Search',ux:{w:'Visitors arrive with a place in mind: where they lived, or where it happened. So search comes first, sits top-centre and is always reachable. It starts collapsed to protect the map view.',p:['User goal first','Recognition over recall']},ui:{w:'A glass pill with a quiet placeholder in muted #A9A597, which keeps AA contrast on the dark glass. Inter 13 to 14px is large enough to read without shouting.',tk:[['#a9a597','Muted #A9A597']],f:'Inter 400 · 13px'}},
pins:{n:'Memory lights',ux:{w:'Each light is one memory. Dense areas group into a counted cluster so a city never turns into a blob, and zooming splits it apart. One tap opens the memory right there, with no page change.',p:['Direct manipulation','One tap']},ui:{w:'Six flame colours (gold, ember, coral, jade, lavender, periwinkle) let people choose the colour that feels like the person they lost. Colour carries personality here, not status, and the glow makes each one feel lit.',tk:[['#fbbf24','Gold'],['#ff8a3d','Ember'],['#ff6b57','Coral'],['#2fd08a','Jade'],['#a78bfa','Lavender'],['#6f8cff','Periwinkle']]}},
count:{n:'Lights counter',ux:{w:'A small piece of social proof: "74 lights glowing" tells a new visitor the map is alive. It is also a door to the full list of memories, so browsing is one tap away.',p:['Social proof','Shortcut to browse']},ui:{w:'Glass pill with the number in Inter 700 and the label muted. It reads as a quiet fact rather than a button, but is still tappable.',tk:[['#f4f1e8','Ink'],['#a9a597','Muted']],f:'Inter 700 / 400'}},
cta:{n:'Primary action',ux:{w:'The one primary action: bottom-centre, reachable by thumb on a phone and clear of the top controls. It is the loudest element on the screen and its label says what happens next.',p:['One primary action','Fitts’s law','Thumb zone']},ui:{w:'The only solid gold surface on the screen: a #FCD34D to #D98A0B gradient with dark text (#1A1204), contrast above 9:1. Because nothing else is solid gold, it cannot be missed.',tk:[['#fbbf24','Gold #FBBF24'],['#1a1204','Text #1A1204']],f:'Inter 600'}},
zoom:{n:'Zoom controls',ux:{w:'Standard map zoom controls stay where people already expect them. On a phone they are dropped in favour of pinch.',p:['Familiar patterns']},ui:{w:'Same glass as the other controls, so the interface speaks one visual language.',tk:[['#18181e','Glass fill']]}},
attr:{n:'Map credit',ux:{w:'Map data credit (OpenStreetMap, CARTO) is required. It is kept small but readable and never hidden.',p:['Honest attribution']},ui:{w:'10px Inter at about 45% opacity: present for the licence, invisible to the eye until needed.',tk:[['#f4f1e8','Ink at 45%']],f:'Inter 400 · 10px'}},
card:{n:'Memory card',ux:{w:'A card, not a new page. The map stays visible behind it, so the person keeps their place and context, and closing the card returns them exactly where they were.',p:['Context preserved','Overlay over navigation']},ui:{w:'Dark glass with a soft edge glow tinted by that memory’s own flame colour, so every card feels personal while sharing one layout.',tk:[['#ff6b57','Memory colour'],['#fbbf24','Gold hairline']]}},
chip:{n:'Relationship',ux:{w:'Relationship comes first (Wife, Friend, Father). In one glance you know who is remembered, before reading a word.',p:['Scannability']},ui:{w:'A pill tinted with the memory’s flame colour and a line icon. Colour and shape repeat from the map, so the chip and the light on the map clearly belong together.',tk:[['#ff6b57','Coral']]}},
title:{n:'Name',ux:{w:'The name or title is the headline: the largest text in the card so people can scan a series of memories quickly.',p:['Typographic hierarchy']},ui:{w:'Inter 700, tight tracking (-2.5%), warm white. Weight contrast against the light quote text below creates hierarchy without needing extra colours.',tk:[['#f4f1e8','Ink']],f:'Inter 700 · 24px'}},
meta:{n:'Place and date',ux:{w:'Where and when anchor the memory to the map and give it context without taking attention from the words.',p:['Context']},ui:{w:'Small, muted Inter with a pin glyph. Coordinates can be set in mono as a quiet location stamp.',tk:[['#a9a597','Muted']],f:'Inter 400 · 12px'}},
quote:{n:'The memory itself',ux:{w:'The words people wrote are the emotional core, so they get the most room. Long texts scroll inside the card instead of stretching it, so the layout never jumps.',p:['Emotional core first','Stable layout']},ui:{w:'Inter 300 to 400 at 16px with 1.5 line height, set in a soft panel. The light weight keeps the tone gentle and readable on dark.',tk:[['#e9e5d8','Soft white']],f:'Inter 300 · 16px'}},
song:{n:'Song',ux:{w:'A memory can carry a song. Spotify only: one familiar, trusted player instead of many options.',p:['Fewer choices']},ui:{w:'The Spotify player keeps its own recognisable look and green accent. It is trusted by users, so we do not restyle it.',tk:[['#1ed760','Spotify green']]}},
light:{n:'Light it',ux:{w:'"Light it" is the one emotional action on a memory: a single tap adds your flame. No account, no form, and the biggest control in the card.',p:['Low effort','Primary action']},ui:{w:'A coral gradient button, matching the memory’s flame. On tap the whole screen blooms in that colour, which is the red glow you see in the film.',tk:[['#ff6b57','Coral #FF6B57']]}},
iconrow:{n:'Share and next',ux:{w:'Share and previous/next let people pass a memory on or keep browsing without returning to the map. Touch targets stay at least 40px.',p:['Flow','Touch targets']},ui:{w:'Small glass icon buttons, deliberately quieter than "Light it" so the card has exactly one focal action.',tk:[['#18181e','Glass fill']]}},
modal:{n:'Add a memory',ux:{w:'One short form on one screen. Almost everything is optional, so adding a memory takes under a minute and nobody is blocked by missing details.',p:['Short form','Optional fields']},ui:{w:'Same glass language as the card, with a faint gold edge. "Dedicate a memory" is Inter 700 and tells the person what this moment means.',tk:[['#fbbf24','Gold edge'],['#f4f1e8','Ink']],f:'Inter 700 · 20px'}},
rel:{n:'Relationship',ux:{w:'A dropdown (Mother, Father, Friend and so on) is quick to answer and powers filtering when browsing later.',p:['Recognition over recall']},ui:{w:'Filled field with a muted placeholder and a chevron. Fields share one height and radius for a calm rhythm.',tk:[['#a9a597','Muted']]}},
name:{n:'Name or title',ux:{w:'Free text for the loved one’s name or a short title such as "For Jason". Free text is the most forgiving format.',p:['Forgiving input']},ui:{w:'Same field style as every other input: consistency means no learning curve.',tk:[['#a9a597','Muted']]}},
place:{n:'Place',ux:{w:'The place is filled in from the tap on the map, so the user does not retype it, and "Change spot" stays visible for corrections.',p:['Reduce typing','Easy correction']},ui:{w:'Read-only look until edited, with a small gold "Change spot" text link as the only accent.',tk:[['#fbbf24','Gold link']]}},
when:{n:'When',ux:{w:'An optional date as free text ("Summer 2019"), so nobody is forced to remember an exact day.',p:['Optional','Human language']},ui:{w:'Muted placeholder with an example, which teaches the format without a label.',tk:[['#a9a597','Muted']]}},
note:{n:'Your memory',ux:{w:'A generous text area because this is the memory itself. The placeholder gives a gentle prompt, not a rule.',p:['Space to write','Gentle prompt']},ui:{w:'A taller field with a soft placeholder. Taller means more welcoming to longer writing.',tk:[['#a9a597','Muted']]}},
colour:{n:'Flame colour',ux:{w:'Choosing a flame colour is a small personal act that makes the light theirs. Six options is enough to feel personal without causing decision fatigue.',p:['Personalisation','Limited choices']},ui:{w:'Six round swatches with a soft glow. The selected one gets a gold ring, so selection is shown by shape as well as colour.',tk:[['#fbbf24','Gold'],['#ff8a3d','Ember'],['#ff6b57','Coral'],['#2fd08a','Jade'],['#a78bfa','Lavender'],['#6f8cff','Periwinkle']]}},
spotify:{n:'Spotify link',ux:{w:'Pasting a link is easier than searching inside the app, and it keeps the product light and Spotify-only.',p:['Less to build, less to learn']},ui:{w:'Same field style, with a small music glyph and an example in the placeholder.',tk:[['#1ed760','Spotify green']]}},
submit:{n:'Light the candle',ux:{w:'One clear primary button, the same gold as the home screen, so "gold means the main action" is learned once and works everywhere.',p:['Consistency','One primary action']},ui:{w:'The label names the emotional act instead of saying "Submit". Same gold gradient and dark text as the home action.',tk:[['#fbbf24','Gold #FBBF24'],['#1a1204','Text']],f:'Inter 600'}}
};
/* ---------- geometry ---------- */
function P(id,x,y,w,c,big){return{id:id,t:'pin',x:x,y:y,w:w,c:c,big:big}}
var D={
home:[
{id:'map',t:'map',x:0,y:0,w:100,h:100},{id:'logo',t:'logo',x:2,y:3.5,w:13,h:6.5},{id:'search',t:'search glass',x:39,y:3.5,w:22,h:7.5},{id:'tools',t:'tools',x:77,y:3.5,w:21,h:7.5},
P('pins',22,32,2.8,'#fbbf24'),P('pins',45,50,2.4,'#ff6b57'),P('pins',62,38,3.6,'#2fd08a',1),P('pins',73,63,2.6,'#a78bfa'),P('pins',33,66,2.2,'#6f8cff'),P('pins',52,27,2.2,'#ff8a3d'),
{id:'count',t:'count glass',x:2,y:86,w:17,h:7,html:'<b>74</b><small>lights glowing</small>'},{id:'cta',t:'cta',x:37,y:85.5,w:26,h:9,html:'Share Memory'},{id:'zoom',t:'zoom',x:95,y:78,w:3,h:14,html:'<span>+</span><span>−</span>'},{id:'attr',t:'attr',x:76,y:96.3,w:22,h:2.6,html:'© OpenStreetMap · CARTO'}],
memory:[
{id:'map',t:'map',x:0,y:0,w:100,h:100},{id:'logo',t:'logo',x:2,y:3.5,w:13,h:6.5},{id:'tools',t:'tools',x:77,y:3.5,w:21,h:7.5},P('pins',58,34,3,'#ff6b57',1),P('pins',75,52,2.4,'#fbbf24'),P('pins',66,70,2.2,'#6f8cff'),
{id:'card',t:'card',x:3,y:28,w:33,h:66},{id:'chip',t:'chip',x:5.5,y:31,w:9,h:5.5,html:'● Wife'},{id:'title',t:'title',x:5.5,y:38,w:28,h:6,html:'Arthur &amp; Claire'},{id:'meta',t:'meta',x:5.5,y:44.5,w:28,h:4,html:'Paris, France · June 2021'},
{id:'quote',t:'quote',x:5.5,y:50,w:28,h:17,html:'“Under the Eiffel Tower where we promised forever. Always my greatest adventure.”'},{id:'song',t:'song',x:5.5,y:69,w:28,h:10,html:'<i></i><div><span>Sunday Kitchen</span><small>Spotify</small></div>'},
{id:'light',t:'light',x:5.5,y:81.5,w:17,h:8.5,html:'Light it · 42'},{id:'iconrow',t:'iconrow',x:24,y:81.5,w:10,h:8.5,html:'<s></s><s></s>'}],
form:[
{id:'map',t:'map',x:0,y:0,w:100,h:100},{id:'modal',t:'modal',x:27,y:6,w:46,h:88},{id:'modal',t:'mh',x:30,y:9,w:35,h:6,html:'Dedicate a memory'},
{t:'lbl',x:30,y:17,w:18,h:3,html:'Relationship'},{id:'rel',t:'field',x:30,y:20.5,w:19,h:7,html:'Mother ▾'},{t:'lbl',x:52,y:17,w:18,h:3,html:'Loved one’s name'},{id:'name',t:'field',x:52,y:20.5,w:19,h:7,html:'e.g. For Mom'},
{id:'place',t:'field',x:30,y:30,w:19,h:7,html:'Neukölln, Germany'},{id:'when',t:'field',x:52,y:30,w:19,h:7,html:'e.g. Summer 2018'},{id:'note',t:'field ta',x:30,y:40,w:41,h:14,html:'Write an unforgettable moment…'},
{t:'lbl',x:30,y:56.5,w:18,h:3,html:'Flame colour'},{id:'colour',t:'sw',x:30,y:60,w:41,h:6,sw:1},{id:'spotify',t:'field',x:30,y:69,w:41,h:7,html:'Paste a Spotify link'},{id:'submit',t:'cta',x:30,y:80,w:41,h:9,html:'Light the candle'}]
};
var M={
home:[
{id:'map',t:'map',x:0,y:0,w:100,h:100},{id:'logo',t:'logo',x:5,y:3,w:38,h:4.2},{id:'tools',t:'tools',x:55,y:2.6,w:40,h:5.2},{id:'search',t:'search glass',x:5,y:9.5,w:90,h:6.5},
P('pins',20,30,6,'#fbbf24'),P('pins',52,43,5,'#ff6b57'),P('pins',72,26,7.5,'#2fd08a',1),P('pins',28,57,4.5,'#6f8cff'),P('pins',66,62,5.5,'#a78bfa'),
{id:'count',t:'count glass',x:5,y:83,w:46,h:5,html:'<b>74</b><small>lights glowing</small>'},{id:'cta',t:'cta',x:5,y:89.5,w:90,h:6.5,html:'Share Memory'},{id:'attr',t:'attr',x:42,y:97.2,w:55,h:1.8,html:'© OpenStreetMap · CARTO'}],
memory:[
{id:'map',t:'map',x:0,y:0,w:100,h:100},{id:'logo',t:'logo',x:5,y:3,w:38,h:4.2},{id:'tools',t:'tools',x:55,y:2.6,w:40,h:5.2},P('pins',60,18,7,'#ff6b57',1),P('pins',22,28,5,'#fbbf24'),
{id:'card',t:'card',x:3,y:36,w:94,h:61},{id:'chip',t:'chip',x:7,y:38.6,w:24,h:3.8,html:'● Wife'},{id:'title',t:'title',x:7,y:44,w:86,h:4.6,html:'Arthur &amp; Claire'},{id:'meta',t:'meta',x:7,y:48.8,w:86,h:3,html:'Paris, France · June 2021'},
{id:'quote',t:'quote',x:7,y:53,w:86,h:15,html:'“Under the Eiffel Tower where we promised forever. Always my greatest adventure.”'},{id:'song',t:'song',x:7,y:70,w:86,h:8.4,html:'<i></i><div><span>Sunday Kitchen</span><small>Spotify</small></div>'},
{id:'light',t:'light',x:7,y:81,w:56,h:6.6,html:'Light it · 42'},{id:'iconrow',t:'iconrow',x:66,y:81,w:27,h:6.6,html:'<s></s><s></s>'}],
form:[
{id:'map',t:'map',x:0,y:0,w:100,h:100},{id:'modal',t:'modal',x:3,y:5,w:94,h:78},{id:'modal',t:'mh',x:7,y:7,w:86,h:4.4,html:'Dedicate a memory'},
{id:'rel',t:'field',x:7,y:13,w:86,h:4.8,html:'Relationship: Mother ▾'},{id:'name',t:'field',x:7,y:19,w:86,h:4.8,html:'Loved one’s name'},{id:'place',t:'field',x:7,y:25,w:52,h:4.8,html:'Neukölln, Germany'},{id:'when',t:'field',x:62,y:25,w:31,h:4.8,html:'When'},
{id:'note',t:'field ta',x:7,y:31,w:86,h:12,html:'Write an unforgettable moment…'},{id:'colour',t:'sw',x:7,y:45,w:86,h:4.6,sw:1},{id:'spotify',t:'field',x:7,y:51,w:86,h:4.8,html:'Paste a Spotify link'},{id:'submit',t:'cta',x:7,y:58,w:86,h:6.5,html:'Light the candle'}]
};
var TABS=[['home','Map'],['memory','Memory card'],['form','Add a memory']];
var COL=[
['#07070a','Night','#07070A','The base of everything. Near-black reads as a night sky, makes every light glow, lowers glare for an emotional product, and saves battery on OLED phones.'],
['#fbbf24','Gold','#FBBF24','The candle flame, and the only action colour. Used for the primary button, the logo accent and selection. Because it is rare, it always means "this matters".'],
['#ffe9a8','Glow','#FFE9A8','The soft halo around lights and highlights. Lighter and warmer than gold so glows feel like real light, not paint.'],
['#f3e2ad','Cream','#F3E2AD','A warm paper tone for quiet accents and print. It keeps the gold family but is gentle enough for larger areas.'],
['#c9c9cf','Silver','#C9C9CF','The second hand in the artwork. A neutral that gives gold something to contrast with, so the palette is not only yellow.'],
['#f4f1e8','Ink','#F4F1E8','Text colour. A warm white is softer than pure #FFFFFF, so long reading on dark causes less eye strain while keeping about 17:1 contrast.'],
['#a9a597','Muted','#A9A597','Secondary text and placeholders. Chosen to still pass AA contrast on the dark glass.'],
['#ff6b57','Memory colours','6 flames','Gold, Ember, Coral, Jade, Lavender and Periwinkle. Each person picks the one that feels like the one they lost, so colour tells personality, not category.']
];
var FNT=[
['Inter','Inter','200 to 800 · the website','The workhorse for all site text. Neutral, very legible at 11 to 16px, and one variable family gives a full hierarchy (200 for display, 400 body, 700 headings) with a single font file.','Inter'],
['Hanken Grotesk','Hanken Grotesk','300 · brand headlines','Used on cards, posters and the film. A friendly geometric sans whose light weight feels calm and modern at large sizes.','Hanken Grotesk'],
['Lora','Lora Italic','Italic · accent words','The human voice: one or two emotional words in gold italics (memory, always). A serif italic feels handwritten and warm next to the clean sans.','Lora'],
['IBM Plex Mono','IBM Plex Mono','400 · labels and coordinates','Small caps with wide tracking for labels and coordinates. The precise, technical tone balances the emotional serif.','IBM Plex Mono']
];
/* ---------- state ---------- */
var mq=window.matchMedia('(max-width:700px), (orientation:portrait) and (max-width:900px)');
var st={mode:'ux',dev:mq.matches?'m':'d',scr:'home',manual:false,sel:null};
try{var sm=localStorage.getItem('wmode');if(sm==='ux'||sm==='ui')st.mode=sm}catch(e){}
root.innerHTML='<div class="mono">Design process</div><h2>From wireframe <em>to interface.</em></h2><p class="lead">Switch between the structure (UX) and the finished look (UI). Hover or tap any box to see why it is there.</p>'+
'<div class="wctl"><div class="seg big" role="group" aria-label="UX or UI"><button data-m="ux">UX</button><button data-m="ui">UI</button></div><div class="seg" role="group" aria-label="Device"><button data-d="d">Desktop</button><button data-d="m">Mobile</button></div><div class="wtabs" role="group" aria-label="Screen"></div></div>'+
'<div class="wgrid"><div class="wstage"><div class="wframe" id="wf"></div></div><aside class="wpanel" aria-live="polite"><div class="mono k" id="wk"></div><h3 id="wh"></h3><p id="wp"></p><div class="pr" id="wpr"></div><div class="tk" id="wtk"></div><div class="mono wlegtitle">All elements</div><div class="wleg" id="wleg"></div></aside></div>'+
'<div id="wcolor"><div class="mono">Colour</div><div class="wsw" id="wsw"></div><div class="mono">Typography</div><div class="wfonts" id="wfonts" style="margin-top:14px"></div><div class="wreason" id="wreason">Tap a colour or a typeface to see why it was chosen.</div></div>';
var $=function(s){return root.querySelector(s)};
var wf=$('#wf'),tabs=$('.wtabs');
TABS.forEach(function(t){var b=document.createElement('button');b.textContent=t[1];b.dataset.s=t[0];b.type='button';tabs.appendChild(b)});
function boxes(){return(st.dev==='d'?D:M)[st.scr]}
function ids(){var seen={},o=[];boxes().forEach(function(b){if(b.id&&!seen[b.id]){seen[b.id]=1;o.push(b.id)}});return o}
function html(b){if(b.t==='logo')return'<i></i>After<b>glow</b>';if(b.t==='tools')return'<s></s><s></s><s></s><s></s>';if(b.t.indexOf('search')===0)return'Search a country or city';
 if(b.sw)return SW.map(function(c,i){return'<s class="'+(i===0?'sel':'')+'" style="--c:'+c+'"></s>'}).join('');return b.html||''}
function render(){
 wf.className='wframe dev-'+st.dev+' '+st.mode;var n=0,num={};
 var out='';boxes().forEach(function(b){
  var h=b.h,w=b.w;if(b.t==='pin'){h=w*(st.dev==='d'?1.6:9/19)}
  var st2='left:'+b.x+'%;top:'+b.y+'%;width:'+w+'%;height:'+h+'%;';
  var cls='wb t-'+b.t.split(' ').join(' t-');
  if(b.t==='pin'){st2+='--c:'+b.c+';';if(b.big)cls+=' big'}
  if(b.id&&!num[b.id]){num[b.id]=++n}
  var badge=b.id&&b.t!=='pin'&&b.t!=='mh'?'<span class="n">'+num[b.id]+'</span>':(b.t==='pin'&&!b.big&&b.id&&!num['_p'+b.id]?(num['_p'+b.id]=1,'<span class="n">'+num[b.id]+'</span>'):'');
  if(b.id){out+='<button type="button" class="'+cls+'" data-id="'+b.id+'" style="'+st2+'" aria-label="'+(R[b.id]?R[b.id].n:b.id)+'">'+html(b)+badge+'</button>'}
  else out+='<div class="'+cls+'" style="'+st2+';pointer-events:none">'+html(b)+'</div>'});
 wf.innerHTML=out;
 var lg='';ids().forEach(function(id,i){lg+='<button type="button" data-id="'+id+'"><b>'+(i+1)+'</b>'+R[id].n+'</button>'});$('#wleg').innerHTML=lg;
 root.querySelectorAll('.seg [data-m]').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.m===st.mode)});
 root.querySelectorAll('.seg [data-d]').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.d===st.dev)});
 tabs.querySelectorAll('button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.s===st.scr)});
 $('#wcolor').classList.toggle('off',st.mode!=='ui');
 size();select(ids().indexOf(st.sel)>-1?st.sel:null)}
function size(){wf.style.setProperty('--u',(wf.getBoundingClientRect().width/100)+'px')}
function select(id){
 st.sel=id;wf.querySelectorAll('.wb').forEach(function(b){b.classList.toggle('on',!!id&&b.dataset.id===id)});
 root.querySelectorAll('#wleg button').forEach(function(b){b.classList.toggle('on',b.dataset.id===id)});
 var k=$('#wk'),h=$('#wh'),p=$('#wp'),pr=$('#wpr'),tk=$('#wtk');pr.innerHTML='';tk.innerHTML='';
 if(!id){k.textContent=st.mode.toUpperCase()+' · '+(st.dev==='d'?'Desktop':'Mobile');
  h.textContent=st.mode==='ux'?'Structure first':'Then the finish';
  p.textContent=st.mode==='ux'?'This wireframe shows only structure: what is on the screen, how big it is and where it sits. Hover (or tap) any numbered box to see the reasoning behind it.':'The same layout with colour, type and glow applied. Hover (or tap) any element to see why it looks the way it does, and scroll down for the full colour and type reasoning.';return}
 var r=R[id],d=r[st.mode];k.textContent=st.mode.toUpperCase()+' · '+r.n;h.textContent=r.n;p.textContent=d.w;
 if(st.mode==='ux')pr.innerHTML=d.p.map(function(x){return'<span>'+x+'</span>'}).join('');
 else{var t=(d.tk||[]).map(function(c){return'<i><u style="--c:'+c[0]+'"></u>'+c[1]+'</i>'});if(d.f)t.push('<i><u style="--c:transparent"></u>'+d.f+'</i>');tk.innerHTML=t.join('')}}
wf.addEventListener('mouseover',function(e){var b=e.target.closest('.wb[data-id]');if(b&&b.dataset.id!==st.sel)select(b.dataset.id)});
wf.addEventListener('click',function(e){var b=e.target.closest('.wb[data-id]');if(b)select(b.dataset.id)});
wf.addEventListener('focusin',function(e){var b=e.target.closest('.wb[data-id]');if(b&&b.dataset.id!==st.sel)select(b.dataset.id)});
root.addEventListener('click',function(e){var m=e.target.closest('[data-m]'),d=e.target.closest('[data-d]'),s=e.target.closest('[data-s]'),l=e.target.closest('#wleg [data-id]');
 if(m){st.mode=m.dataset.m;try{localStorage.setItem('wmode',st.mode)}catch(x){}render()}
 else if(d){st.dev=d.dataset.d;st.manual=true;render()}
 else if(s){st.scr=s.dataset.s;st.sel=null;render()}
 else if(l)select(l.dataset.id)});
mq.addEventListener?mq.addEventListener('change',function(){if(!st.manual){st.dev=mq.matches?'m':'d';render()}}):mq.addListener(function(){if(!st.manual){st.dev=mq.matches?'m':'d';render()}});
if(window.ResizeObserver)new ResizeObserver(size).observe(wf);addEventListener('resize',size);
/* colour and type */
$('#wsw').innerHTML=COL.map(function(c,i){return'<button type="button" data-c="'+i+'"><i style="--c:'+c[0]+'"></i><div><span>'+c[1]+'</span><small>'+c[2]+'</small></div></button>'}).join('');
$('#wfonts').innerHTML=FNT.map(function(f,i){return'<button type="button" data-f="'+i+'"><em style="font-family:\''+f[4]+'\',sans-serif'+(f[0]==='Lora'?';font-style:italic':'')+'">Aa</em><b style="font-weight:400">'+f[1]+'</b><br><small>'+f[2]+'</small></button>'}).join('');
function why(t,idx,set){$('#wreason').innerHTML=t;root.querySelectorAll('#wsw button,#wfonts button').forEach(function(b){b.classList.remove('on')});set.classList.add('on')}
['#wsw','#wfonts'].forEach(function(s){var el=$(s);function f(e){var b=e.target.closest('button');if(!b)return;if(b.dataset.c!==undefined){var c=COL[+b.dataset.c];why('<b>'+c[1]+'</b> · '+c[2]+'<br>'+c[3],0,b)}else{var q=FNT[+b.dataset.f];why('<b>'+q[1]+'</b> · '+q[2]+'<br>'+q[3],0,b)}}el.addEventListener('click',f);el.addEventListener('mouseover',f)});
render();
window.__wire={st:st,render:render,select:select};
})();
