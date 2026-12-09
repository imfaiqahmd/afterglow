# full-body silhouettes, viewBox 0 0 400 520 (feet at y=500)
man='''
<g id="man">
<ellipse cx="0" cy="30" rx="20" ry="25"/>
<path d="M-8 48H8L10 70H-10Z"/>
<path d="M-48 80C-30 68 30 68 48 80L44 150L40 260H-40L-44 150Z"/>
<path d="M-48 84L-56 170L-58 255" fill="none" stroke="currentColor" stroke-width="21" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="-58" cy="262" r="10"/>
<path d="M-38 250H0L-4 380L-8 492H-36L-34 380Z"/>
<path d="M38 250H0L4 380L8 492H36L34 380Z"/>
<path d="M-38 488H-6L2 500H-44Z"/><path d="M38 488H6L-2 500H44Z"/>
</g>'''
def man_arm_right(): return '<path d="M48 84L56 170L58 255" fill="none" stroke="currentColor" stroke-width="21" stroke-linecap="round" stroke-linejoin="round"/><circle cx="58" cy="262" r="10"/>'
woman='''
<g id="woman">
<ellipse cx="0" cy="30" rx="19" ry="24"/>
<circle cx="-4" cy="6" r="19"/><path d="M-20 24C-26 60 -18 80 -8 88L2 80C-8 60 -8 44 -2 24Z"/>
<path d="M-7 46H7L9 70H-9Z"/>
<path d="M-34 80C-20 70 20 70 34 80L26 168L58 330H-58L-26 168Z"/>
<path d="M-36 84L-44 170L-46 245" fill="none" stroke="currentColor" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="-46" cy="252" r="8"/>
<path d="M-20 326H-2L-4 420L-8 492H-24L-22 420Z"/>
<path d="M20 326H2L4 420L8 492H24L22 420Z"/>
<path d="M-24 490H-6L2 500H-30Z"/><path d="M24 490H6L-2 500H30Z"/>
</g>'''
woman_arm_right='<path d="M36 84L44 170L46 245" fill="none" stroke="currentColor" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/><circle cx="46" cy="252" r="8"/>'
# child (girl with pigtails) height ~ 270 units, feet at 0, origin center-bottom
girl='''
<g>
<circle cx="0" cy="-232" r="22"/>
<circle cx="-27" cy="-226" r="9"/><circle cx="27" cy="-226" r="9"/>
<path d="M-7 -212H7L8 -196H-8Z"/>
<path d="M-20 -198C-10 -204 10 -204 20 -198L16 -150L34 -92H-34L-16 -150Z"/>
<path d="M-12 -94H-2L-3 -22L-4 0H-14L-13 -22Z"/><path d="M12 -94H2L3 -22L4 0H14L13 -22Z"/>
<path d="M-16 -4H-3L0 3H-22Z"/><path d="M16 -4H3L0 3H22Z"/>
</g>'''
# cat sitting, facing right
cat='''
<g>
<path d="M196 118L198 52L240 92Z"/><path d="M252 92L296 54L296 120Z"/>
<ellipse cx="246" cy="150" rx="56" ry="50"/>
<path d="M206 176C168 220 138 290 134 380C132 452 150 500 196 502L312 502C340 498 344 462 328 432C316 404 304 330 296 184Z"/>
<path d="M150 496C70 506 46 440 78 388" fill="none" stroke="currentColor" stroke-width="26" stroke-linecap="round"/>
</g>'''
# dog standing side, facing right
dog='''
<g>
<path d="M120 190C150 168 250 168 290 186C300 200 300 250 292 284L120 290C108 260 108 220 120 190Z"/>
<path d="M276 196L318 120C332 100 352 98 360 110L388 128C398 134 396 150 384 154L356 160L330 200Z"/>
<path d="M298 104L314 62L338 92Z"/>
<path d="M122 205C84 190 62 150 54 108" fill="none" stroke="currentColor" stroke-width="20" stroke-linecap="round"/>
<path d="M146 270L142 392L136 496H172L170 392L178 288Z"/>
<path d="M262 270L268 392L264 496H300L296 392L292 290Z"/>
<path d="M170 270L176 392L196 496H226L214 392L224 280Z"/>
<path d="M222 276L224 392L230 496H262L254 392L258 284Z"/>
</g>'''
