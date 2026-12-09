S='stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"'
def L(x1,y1,x2,y2,w): return f'<path d="M{x1} {y1}L{x2} {y2}" {S} stroke-width="{w}" fill="none"/>'
def man(arm_r=None):
    g=f'<circle cx="0" cy="38" r="25"/><path d="M-10 58H10L12 82H-12Z"/>'
    g+=f'<path d="M-44 96Q-44 78 -24 76L24 76Q44 78 44 96L40 262Q0 272 -40 262Z" {S} stroke-width="6"/>'
    g+=L(-52,100,-60,236,23)+f'<ellipse cx="-61" cy="252" rx="11" ry="15"/>'
    if arm_r: g+=arm_r
    else: g+=L(52,100,60,236,23)+f'<ellipse cx="61" cy="252" rx="11" ry="15"/>'
    g+=L(-20,262,-24,478,36)+L(20,262,24,478,36)
    g+=f'<path d="M-42 478H-8L-4 498H-52Q-52 484 -42 478Z"/><path d="M42 478H8L4 498H52Q52 484 42 478Z"/>'
    return g
def woman(arm_r=None):
    g='<circle cx="0" cy="40" r="23"/>'
    g+='<path d="M-24 34Q-30 24 -22 12Q0 -4 22 12Q30 24 24 34L26 96Q10 100 0 88Q-10 100 -26 96Z"/>'
    g+='<path d="M-8 58H8L10 82H-10Z"/>'
    g+=f'<path d="M-32 94Q-32 80 -16 78L16 78Q32 80 32 94L26 178L66 372Q0 384 -66 372L-26 178Z" {S} stroke-width="6"/>'
    g+=L(-38,98,-48,212,16)+'<ellipse cx="-49" cy="226" rx="9" ry="13"/>'
    if arm_r: g+=arm_r
    else: g+=L(38,98,48,212,16)+'<ellipse cx="49" cy="226" rx="9" ry="13"/>'
    g+=L(-14,372,-16,486,19)+L(14,372,16,486,19)
    g+='<path d="M-26 484H-7L-4 498H-34Q-34 488 -26 484Z"/><path d="M26 484H7L4 498H34Q34 488 26 484Z"/>'
    return g
def girl():
    g='<circle cx="0" cy="-236" r="22"/><circle cx="-28" cy="-224" r="9"/><circle cx="28" cy="-224" r="9"/>'
    g+='<path d="M-6 -216H6V-204H-6Z"/>'
    g+=f'<path d="M-17 -204Q0 -210 17 -204L14 -160L36 -92Q0 -84 -36 -92L-14 -160Z" {S} stroke-width="4"/>'
    g+=L(-9,-96,-10,-8,12)+L(9,-96,10,-8,12)
    g+='<path d="M-17 -10H-4L0 2H-24Z"/><path d="M17 -10H4L0 2H24Z"/>'
    return g
def boy():
    g='<circle cx="0" cy="-236" r="23"/>'
    g+='<path d="M-6 -214H6V-202H-6Z"/>'
    g+=f'<path d="M-24 -196Q0 -206 24 -196L22 -108H-22Z" {S} stroke-width="5"/>'
    g+=L(-9,-110,-10,-10,15)+L(9,-110,10,-10,15)
    g+='<path d="M-18 -10H-3L0 2H-26Z"/><path d="M18 -10H3L0 2H26Z"/>'
    return g
cat=f'''<g>
<path d="M192 96L194 18Q198 10 206 16L248 62Z"/><path d="M250 62L292 16Q300 10 304 18L306 96Z"/>
<ellipse cx="249" cy="104" rx="62" ry="56"/>
<path d="M214 144Q150 220 140 340Q132 470 176 500H318Q350 496 346 462Q338 420 318 392Q304 300 292 144Z"/>
<path d="M326 486Q420 500 430 410Q438 340 392 316" {S} stroke-width="26" fill="none"/>
</g>'''
dog=f'''<g>
<path d="M104 190Q130 168 200 170L282 172Q306 190 304 236Q296 262 270 268Q250 300 232 300L170 300Q146 300 130 276Q100 250 104 190Z"/>
<path d="M270 196L304 112Q316 88 340 92L384 112Q404 120 398 142Q392 158 372 158L350 160L330 214Z"/>
<path d="M300 100L312 46Q322 42 332 52L346 92Z"/>
<path d="M312 112Q340 130 336 176Q334 192 322 188Q316 150 300 128Z"/>
<path d="M112 204Q74 186 56 120" {S} stroke-width="22" fill="none"/>
<path d="M140 270L150 380L146 486" {S} stroke-width="32" fill="none"/>
<path d="M190 290L200 484" {S} stroke-width="28" fill="none"/>
<path d="M244 290L238 484" {S} stroke-width="28" fill="none"/>
<path d="M284 262L294 380L290 486" {S} stroke-width="30" fill="none"/>
</g>'''
