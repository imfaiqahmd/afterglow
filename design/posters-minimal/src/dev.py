import OpenEXR,numpy as np
def rd(f):
    c=OpenEXR.File(f).channels();k=[x for x in c if x.startswith('RGB')][0] if any(x.startswith('RGB') for x in c) else None
    if k:return np.asarray(c[k].pixels)[...,:3].astype(np.float32)
    return np.stack([np.asarray(c[x].pixels) for x in 'RGB'],-1).astype(np.float32)
def dev(a,e=1.):
    a=np.clip(a*e,0,None);L=a.max(-1,keepdims=True);s=np.where(L>.7,.7+.3*(1-np.exp(-(L-.7)/.3)),L)/np.maximum(L,1e-6);a=a*s   # soft shoulder, keeps the hue
    a=np.where(a<=.0031308,12.92*a,1.055*np.maximum(a,1e-9)**(1/2.4)-.055);return np.clip(a,0,1)
