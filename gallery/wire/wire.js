(function(){
var root=document.getElementById('design');if(!root)return;
var SW=['#fbbf24','#ff8a3d','#ff6b57','#2fd08a','#a78bfa','#6f8cff'];
/* ---------- reasoning ---------- */
var R={
avatar:{n:'Relationship icon',ux:{w:'A round icon for the relationship (rings for a partner, a heart for a mother). It gives the card a face before any text is read.',p:['Recognition','Scannability']},ui:{w:'A round glass disc tinted by the memory’s flame colour with a hairline ring and a line icon. It matches the chip, so the two read as one identity.',tk:[['#ff6b57','Memory colour']]}},
close:{n:'Close',ux:{w:'Always visible in the top-right corner with a target of 40px or more, so leaving is never a puzzle. Closing returns to the map exactly where the person was.',p:['Easy exit','Touch targets']},ui:{w:'A quiet cross in muted ink with no fill: easy to find, but it never competes with the content.',tk:[['#a9a597','Muted']]}},
coords:{n:'Coordinates',ux:{w:'The exact coordinates in a small mono stamp: a precise, quiet detail that anchors the memory to a real point on earth.',p:['Context','Precision']},ui:{w:'Small monospaced type in muted ink, like a map reference. The technical tone balances the emotional words above it.',tk:[['#a9a597','Muted']],f:'Mono 400 · 11px'}},
nav:{n:'Previous / next',ux:{w:'Arrows on the edge of the card let people read one memory after another without going back to the map. The first memory has no previous arrow, so the end of the list is obvious.',p:['Flow','Browse mode']},ui:{w:'Two small glass buttons in a pill, mirroring the other glass controls. The unavailable arrow fades back.',tk:[['#18181e','Glass fill']]}},
spot:{n:'Chosen spot',ux:{w:'Shows exactly where on the map the light will be placed, with a "Change spot" action. People can see the location is already handled and still correct it.',p:['Visibility of status','Easy correction']},ui:{w:'A dashed gold outline says "set by the map, but editable". The gold link is the single accent in the row.',tk:[['#fbbf24','Gold']]}},
logo:{n:'Logo',ux:{w:'Top-left is where people look first and expect a brand. It stays small so the map remains the hero, and tapping it can always bring you back home.',p:['Convention','Visual hierarchy']},ui:{w:'The wordmark is Inter 600 in warm white with "glow" in gold, so the brand colour appears once, at rest, in the corner. The ring mark echoes the comet-ring logo used on the cards and posters.',tk:[['#f4f1e8','Ink #F4F1E8'],['#fbbf24','Gold #FBBF24']],f:'Inter 600'}},
tools:{n:'Utility toolbar',ux:{w:'Rarely used actions are grouped away from the main flow: reset view (globe), memory circles (map), dark/light, About (heart) and language EN/DE. On desktop they form a pill top-right; on a phone they become a slim vertical rail on the right edge, within thumb reach and clear of the bottom buttons. Icons only, because they are familiar and take little space.',p:['Progressive disclosure','Grouping','Thumb zone']},ui:{w:'One glass pill holds all round ghost buttons, with a hairline border, so they sit on the map without competing with it. They stay neutral; gold appears only when active, so gold keeps meaning "the main action". The heart is the only coloured icon: it is the emotional entry to the story.',tk:[['#18181e','Glass fill'],['#ffffff','Hairline 10%'],['#e11d48','Heart']]}},
search:{n:'Search',ux:{w:'Visitors arrive with a place in mind: where they lived, or where it happened. Search is always one tap away: a single round button (top-centre on desktop, top-right on a phone) that expands into a full search bar with quick jumps by relationship and country. Collapsed, it protects the map view.',p:['User goal first','Recognition over recall','Progressive disclosure']},ui:{w:'A round glass button with a line magnifier; opened, it becomes a wide glass pill with a quiet placeholder in muted #A9A597, which keeps AA contrast on the dark glass.',tk:[['#a9a597','Muted #A9A597']],f:'Inter 400 · 13px'}},
pins:{n:'Memory lights',ux:{w:'Each light is one memory. Dense areas group into a counted cluster so a city never turns into a blob, and zooming splits it apart. One tap opens the memory right there, with no page change.',p:['Direct manipulation','One tap']},ui:{w:'Six flame colours (gold, ember, coral, jade, lavender, periwinkle) let people choose the colour that feels like the person they lost. Colour carries personality here, not status, and the glow makes each one feel lit.',tk:[['#fbbf24','Gold'],['#ff8a3d','Ember'],['#ff6b57','Coral'],['#2fd08a','Jade'],['#a78bfa','Lavender'],['#6f8cff','Periwinkle']]}},
count:{n:'Lights counter',ux:{w:'A small piece of social proof: "74 Lights Shining Worldwide" tells a new visitor the map is alive. It is also a door to the full list of memories, so browsing is one tap away. It sits beside the main button so both are reachable in one thumb sweep.',p:['Social proof','Shortcut to browse']},ui:{w:'Glass pill with the number in Inter 800, a hairline divider and the label muted in small caps. It reads as a quiet fact rather than a button, but is still tappable.',tk:[['#f4f1e8','Ink'],['#a9a597','Muted']],f:'Inter 800 / 500'}},
cta:{n:'Primary action',ux:{w:'The one primary action: bottom of the screen, next to the counter, reachable by thumb on a phone and clear of the top controls. It is the loudest element on the screen and its label says what happens next.',p:['One primary action','Fitts’s law','Thumb zone']},ui:{w:'The only solid gold surface on the screen: a #FCD34D to #D98A0B gradient with dark text (#1A1204), contrast above 9:1, and a small red heart. Because nothing else is solid gold, it cannot be missed.',tk:[['#fbbf24','Gold #FBBF24'],['#1a1204','Text #1A1204']],f:'Inter 600'}},
card:{n:'Memory card',ux:{w:'A card, not a new page. The map stays visible behind it, so the person keeps their place and context, and closing the card returns them exactly where they were.',p:['Context preserved','Overlay over navigation']},ui:{w:'Dark glass with a soft edge glow tinted by that memory’s own flame colour, so every card feels personal while sharing one layout.',tk:[['#ff6b57','Memory colour'],['#fbbf24','Gold hairline']]}},
chip:{n:'Relationship',ux:{w:'Relationship comes first (Wife, Friend, Father). In one glance you know who is remembered, before reading a word.',p:['Scannability']},ui:{w:'A pill tinted with the memory’s flame colour and a line icon. Colour and shape repeat from the map, so the chip and the light on the map clearly belong together.',tk:[['#ff6b57','Coral']]}},
title:{n:'Name',ux:{w:'The name or title is the headline: the largest text in the card so people can scan a series of memories quickly.',p:['Typographic hierarchy']},ui:{w:'Inter 700, tight tracking (-2.5%), warm white. Weight contrast against the light quote text below creates hierarchy without needing extra colours.',tk:[['#f4f1e8','Ink']],f:'Inter 700 · 24px'}},
meta:{n:'Place and date',ux:{w:'Where and when anchor the memory to the map and give it context without taking attention from the words.',p:['Context']},ui:{w:'Small, muted Inter with a pin glyph. Coordinates can be set in mono as a quiet location stamp.',tk:[['#a9a597','Muted']],f:'Inter 400 · 12px'}},
quote:{n:'The memory itself',ux:{w:'The words people wrote are the emotional core, so they get the most room. Long texts scroll inside the card instead of stretching it, so the layout never jumps.',p:['Emotional core first','Stable layout']},ui:{w:'Inter 300 to 400 at 16px with 1.5 line height, set in a soft panel. The light weight keeps the tone gentle and readable on dark.',tk:[['#e9e5d8','Soft white']],f:'Inter 300 · 16px'}},
song:{n:'Song',ux:{w:'A memory can carry a song. Spotify only: one familiar, trusted player instead of many options.',p:['Fewer choices']},ui:{w:'The Spotify player keeps its own recognisable look and green accent. It is trusted by users, so we do not restyle it.',tk:[['#1ed760','Spotify green']]}},
light:{n:'Light it',ux:{w:'"Light it up" is the one emotional action on a memory: a single tap adds your flame, and the count of flames already lit is right in the label. No account, no form, and the biggest control in the card.',p:['Low effort','Primary action','Social proof']},ui:{w:'A coral button, matching the memory’s flame. On tap the whole screen blooms in that colour, which is the red glow you see in the film.',tk:[['#ff6b57','Coral #FF6B57']]}},
iconrow:{n:'Share and save',ux:{w:'Two secondary actions: share this memory by link, and download it as a story image. They sit left of the main button and stay at least 40px so they are easy to hit.',p:['Flow','Touch targets']},ui:{w:'Small glass icon buttons, deliberately quieter than "Light it up" so the card has exactly one focal action.',tk:[['#18181e','Glass fill']]}},
modal:{n:'Add a memory',ux:{w:'One short form on one screen. Almost everything is optional, so adding a memory takes under a minute and nobody is blocked by missing details.',p:['Short form','Optional fields']},ui:{w:'Same glass language as the card, with a faint gold edge. "Dedicate a memory" is Inter 700 and tells the person what this moment means.',tk:[['#fbbf24','Gold edge'],['#f4f1e8','Ink']],f:'Inter 700 · 20px'}},
rel:{n:'Relationship',ux:{w:'A dropdown (Mother, Father, Friend and so on) is quick to answer and powers filtering when browsing later.',p:['Recognition over recall']},ui:{w:'Filled field with a muted placeholder and a chevron. Fields share one height and radius for a calm rhythm.',tk:[['#a9a597','Muted']]}},
name:{n:'Name or title',ux:{w:'Free text for the loved one’s name or a short title such as "For Jason". Free text is the most forgiving format.',p:['Forgiving input']},ui:{w:'Same field style as every other input: consistency means no learning curve.',tk:[['#a9a597','Muted']]}},
place:{n:'Place',ux:{w:'The place name is filled in automatically from the chosen spot, so nobody has to type it. It stays editable and optional.',p:['Reduce typing','Easy correction']},ui:{w:'Same field style as every other input, so an auto-filled value needs no special treatment.',tk:[['#a9a597','Muted']]}},
when:{n:'When',ux:{w:'An optional date as free text ("Summer 2019"), so nobody is forced to remember an exact day.',p:['Optional','Human language']},ui:{w:'Muted placeholder with an example, which teaches the format without a label.',tk:[['#a9a597','Muted']]}},
note:{n:'Your memory',ux:{w:'A generous text area because this is the memory itself. The placeholder gives a gentle prompt, not a rule.',p:['Space to write','Gentle prompt']},ui:{w:'A taller field with a soft placeholder. Taller means more welcoming to longer writing.',tk:[['#a9a597','Muted']]}},
colour:{n:'Flame colour',ux:{w:'Choosing a flame colour is a small personal act that makes the light theirs. Six options is enough to feel personal without causing decision fatigue.',p:['Personalisation','Limited choices']},ui:{w:'Six round swatches with a soft glow. The selected one gets a gold ring, so selection is shown by shape as well as colour.',tk:[['#fbbf24','Gold'],['#ff8a3d','Ember'],['#ff6b57','Coral'],['#2fd08a','Jade'],['#a78bfa','Lavender'],['#6f8cff','Periwinkle']]}},
spotify:{n:'Spotify link',ux:{w:'Pasting a link is easier than searching inside the app, and it keeps the product light and Spotify-only.',p:['Less to build, less to learn']},ui:{w:'Same field style, with a small music glyph and an example in the placeholder.',tk:[['#1ed760','Spotify green']]}},
submit:{n:'Light the candle',ux:{w:'One clear primary button, the same gold as the home screen, so "gold means the main action" is learned once and works everywhere.',p:['Consistency','One primary action']},ui:{w:'The label names the emotional act instead of saying "Submit". Same gold gradient and dark text as the home action.',tk:[['#fbbf24','Gold #FBBF24'],['#1a1204','Text']],f:'Inter 600'}}
};
/* ---------- geometry: measured from the live site (px at real size) ---------- */
var FR={d:[1440,900],m:[390,844],f:[390,1024]};
function B(id,t,x,y,w,h,html){return{id:id,t:t,x:x,y:y,w:w,h:h,html:html}}
function P(id,cx,cy,d,c,big){return{id:id,t:'pin',x:cx-d/2,y:cy-d/2,w:d,h:d,c:c,big:big}}
function conv(fr,a){return a.map(function(o){var r={};for(var k in o)r[k]=o[k];r.x=o.x/fr[0]*100;r.w=o.w/fr[0]*100;r.y=o.y/fr[1]*100;r.h=o.h/fr[1]*100;return r})}
var MAP=B(null,'map',0,0,0,0);
var TOOLD='<s></s><s></s><s></s><s></s><s class="lg2"><em>EN</em><em>DE</em></s>';
var TOOLM='<s></s><s></s><s></s><s></s><s class="lg2"><em></em><em></em></s>';
var CNT='<b>74</b><span class="dv"></span><small>Lights Shining<br>Worldwide</small>';
var CNTM='<b>74</b><span class="dv"></span><small>Lights<br>Shining<br>Worldwide</small>';
var CTA='<span class="hrt">♥</span>Share Memory';
var SONG='<i></i><div><span>Sunday Kitchen</span><small>Spotify</small></div>';
var QT='“Under the Eiffel Tower where we promised forever. Always my greatest adventure.”';
var SW1={sw:1};
function F(o){return o}
function sw(id,x,y,w,h){var o=B(id,'sw',x,y,w,h);o.sw=1;return o}
function dHome(){return[B(null,'map',0,0,1440,900),B('logo','logo glass',16,16,146,52),B('search','srchc',694,16,52,52),B('tools','tools',1076,16,348,52,TOOLD),
 P('pins',320,300,40,'#fbbf24'),P('pins',640,470,34,'#ff6b57'),P('pins',900,330,52,'#2fd08a',1),P('pins',1040,560,38,'#a78bfa'),P('pins',470,610,32,'#6f8cff'),P('pins',760,230,32,'#ff8a3d'),
 B('count','count glass',500,822,190,56,CNT),B('cta','cta',698,822,242,56,CTA)]}
function dSheet(){return[B('avatar','avatar',35,441,52,52),B('chip','chip',101,444,70,22,'● WIFE'),B('title','title',101,470,200,24,'Arthur &amp; Claire'),B('close','close',309,427,40,40,'✕'),
 B('meta','meta',35,505,302,19,'Paris, France · June 2021 · last year'),B('quote','quote',35,533,302,87,QT),B('song','song',35,631,302,152,SONG),B('coords','coords',35,796,170,14,'48.86°N, 2.35°E'),
 B('iconrow','iconrow',35,821,96,44,'<s></s><s></s>'),B('light','light',139,822,198,42,'Light it up · 41 lit')]}
var D={
home:dHome(),
memory:[B(null,'map',0,0,1440,900),B('logo','logo glass',16,16,146,52),B('search','srchc',694,16,52,52),B('tools','tools',1076,16,348,52,TOOLD),
 P('pins',640,330,44,'#ff6b57',1),P('pins',900,300,34,'#fbbf24'),P('pins',1040,520,32,'#6f8cff'),P('pins',780,640,30,'#2fd08a'),
 B('count','count glass',500,822,190,56,CNT),B('cta','cta',698,822,242,56,CTA),
 B('card','card',16,420,340,464)].concat(dSheet(),[B('nav','nav',357,634,35,99,'<s>‹</s><s>›</s>')]),
form:[B(null,'map',0,0,1440,900),P('pins',320,300,40,'#fbbf24'),P('pins',1100,500,34,'#ff6b57'),B(null,'scrim',0,0,1440,900),
 B('modal','modal',400,49,640,802),B('close','close',985,60,44,44,'✕'),B(null,'kick',429,78,582,17,'Light a candle on the map'),B('modal','mh',429,97,538,30,'Dedicate a Memory'),
 B(null,'lbl',429,143,284,19,'Relationship'),B('rel','field',429,168,284,46,'❤ Mother ▾'),B(null,'lbl',727,143,284,19,'Loved one’s name or title'),B('name','field',727,168,284,46,'e.g. For Mom, To Lucas'),
 B('spot','crow',429,228,582,58,'<span>📍 50.10°N, 8.60°E</span><u>Change spot</u>'),
 B(null,'lbl',429,300,284,19,'Place (optional)'),B('place','field',429,325,284,46,'Frankfurt am Main, Germany'),B(null,'lbl',727,300,284,19,'When (optional)'),B('when','field',727,325,284,46,'e.g. Summer 2018'),
 B(null,'lbl',429,384,582,19,'Your memory'),B('note','field ta',429,409,582,110,'Write an unforgettable moment or a tribute…'),
 B(null,'lbl',429,540,582,19,'Flame colour'),sw('colour',429,564,582,44),
 B(null,'lbl',429,622,582,19,'Spotify song (optional)'),B('spotify','field ta',429,647,582,70,'Paste a Spotify link or the embed code'),B(null,'hint',429,729,582,17,'In Spotify: Share → Copy link, or Share → Embed track → copy the code.'),
 B('submit','cta',429,770,582,52,'Light the Candle')]
};
function mHome(){return[B(null,'map',0,0,390,844),B('logo','logo glass',12,12,146,52),B('search','srchc',326,12,52,52),B('tools','tools rail',320,282,58,280,TOOLM),
 P('pins',80,230,26,'#fbbf24'),P('pins',215,340,22,'#ff6b57'),P('pins',296,205,34,'#2fd08a',1),P('pins',127,452,20,'#6f8cff'),P('pins',272,495,24,'#a78bfa'),
 B('count','count glass',12,774,158,56,CNTM),B('cta','cta',178,774,200,56,CTA)]}
var M={
home:mHome(),
memory:[B(null,'map',0,0,390,844),B('logo','logo glass',12,12,146,52),B('search','srchc',326,12,52,52),
 P('pins',250,190,34,'#ff6b57',1),P('pins',90,260,24,'#fbbf24'),P('pins',300,290,22,'#6f8cff'),
 B('card','card',12,369,318,465),B('avatar','avatar',31,391,52,52),B('chip','chip',97,393,70,22,'● WIFE'),B('title','title',97,419,138,24,'Arthur &amp; Claire'),B('close','close',283,376,40,40,'✕'),
 B('meta','meta',31,455,280,19,'Paris, France · June 2021'),B('quote','quote',31,483,280,87,QT),B('song','song',31,581,280,152,SONG),B('coords','coords',31,744,170,14,'48.86°N, 2.35°E'),
 B('iconrow','iconrow',31,771,96,44,'<s></s><s></s>'),B('light','light',135,772,176,42,'Light it up · 41 lit'),B('nav','nav',319,582,47,99,'<s>‹</s><s>›</s>')],
form:[B(null,'map',0,0,390,1024),P('pins',80,230,26,'#fbbf24'),P('pins',296,205,34,'#ff6b57'),B(null,'scrim',0,0,390,1024),
 B('modal','modal',0,51,390,973),B('close','close',335,62,44,44,'✕'),B(null,'kick',21,74,348,17,'Light a candle on the map'),B('modal','mh',21,92,304,30,'Dedicate a Memory'),
 B(null,'lbl',21,138,348,19,'Relationship'),B('rel','field',21,163,348,46,'❤ Mother ▾'),B(null,'lbl',21,223,348,19,'Loved one’s name or title'),B('name','field',21,248,348,46,'e.g. For Mom, To Lucas'),
 B('spot','crow',21,308,348,58,'<span>📍 50.10°N, 8.60°E</span><u>Change spot</u>'),
 B(null,'lbl',21,380,348,19,'Place (optional)'),B('place','field',21,405,348,46,'Frankfurt am Main, Germany'),B(null,'lbl',21,464,348,19,'When (optional)'),B('when','field',21,489,348,46,'e.g. Summer 2018'),
 B(null,'lbl',21,549,348,19,'Your memory'),B('note','field ta',21,574,348,110,'Write an unforgettable moment or a tribute…'),
 B(null,'lbl',21,704,348,19,'Flame colour'),sw('colour',21,729,348,44),
 B(null,'lbl',21,787,348,19,'Spotify song (optional)'),B('spotify','field ta',21,812,348,70,'Paste a Spotify link or the embed code'),B(null,'hint',21,893,348,35,'In Spotify: Share → Copy link, or Share → Embed track → copy the code.'),
 B('submit','cta',21,952,348,52,'Light the Candle')]
};
D.home=conv(FR.d,D.home);D.memory=conv(FR.d,D.memory);D.form=conv(FR.d,D.form);
M.home=conv(FR.m,M.home);M.memory=conv(FR.m,M.memory);M.form=conv(FR.f,M.form);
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
function fkey(){return st.dev==='d'?'d':(st.scr==='form'?'f':'m')}
function boxes(){return(st.dev==='d'?D:M)[st.scr]}
function ids(){var seen={},o=[];boxes().forEach(function(b){if(b.id&&!seen[b.id]){seen[b.id]=1;o.push(b.id)}});return o}
function html(b){if(b.t.indexOf('logo')===0)return'<i></i>After<b>glow</b>';if(b.t==='srchc')return'';
 if(b.sw)return SW.map(function(c,i){return'<s class="'+(i===0?'sel':'')+'" style="--c:'+c+'"></s>'}).join('');return b.html||''}
function render(){
 wf.className='wframe dev-'+st.dev+' '+st.mode;var fr=FR[fkey()];wf.style.aspectRatio=fr[0]+'/'+fr[1];var n=0,num={};
 var out='';boxes().forEach(function(b){
  var h=b.h,w=b.w;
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
function size(){var w=wf.getBoundingClientRect().width;wf.style.setProperty('--u',(w/100)+'px');wf.style.setProperty('--k',(w/FR[fkey()][0]))}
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
