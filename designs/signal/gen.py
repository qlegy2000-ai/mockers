import math
W,H=1000,1200
INK="#151515"; BEAM="#F4E7C1"; HATCH="#E2D09B"; DISC="#FFF4D2"; YEL="#FBCD06"
def beam(src_l,src_r,c,r,tilt=0):
    cx,cy=c; mx=(src_l[0]+src_r[0])/2; my=(src_l[1]+src_r[1])/2
    dx,dy=cx-mx,cy-my; L=math.hypot(dx,dy); nx,ny=-dy/L,dx/L
    a=(cx+nx*r*0.97,cy+ny*r*0.97); b=(cx-nx*r*0.97,cy-ny*r*0.97)
    return f"M{src_l[0]},{src_l[1]} L{b[0]:.1f},{b[1]:.1f} L{a[0]:.1f},{a[1]:.1f} L{src_r[0]},{src_r[1]} Z",(mx,my),(cx,cy)
def halftone(src_l,src_r,c,r,step,rmax,clip):
    """Hand-made halftone: dots on a grid aligned with the beam, growing from the source to the disc."""
    import random; rnd=random.Random(7)
    sx,sy=(src_l[0]+src_r[0])/2,(src_l[1]+src_r[1])/2; cx,cy=c
    dx,dy=cx-sx,cy-sy; L=math.hypot(dx,dy); ux,uy=dx/L,dy/L; nx,ny=-uy,ux
    out=[]; i=0
    a=-r*1.1
    while a<=L:
        row=int((a+r)/step)
        off=(step/2 if row%2 else 0)
        b=-r*1.2+off
        while b<=r*1.2:
            x,y=sx+ux*a+nx*b,sy+uy*a+ny*b
            t=max(0,min(1,a/L)); rad=rmax*(0.36+0.64*t**1.4)
            rad*=1+rnd.uniform(-0.12,0.12)
            out.append(f'<circle cx="{x+rnd.uniform(-.6,.6):.1f}" cy="{y+rnd.uniform(-.6,.6):.1f}" r="{rad:.2f}"/>')
            b+=step
        a+=step*0.87
    return f'<g clip-path="url(#{clip})" fill="{BEAM}">{"".join(out)}</g>'
def edges(path):
    return f'<path d="{path}" fill="none" stroke="{BEAM}" stroke-width="4" stroke-linejoin="round" filter="url(#wob2)"/>'
def hatch(src,dst,n,spread,clip):
    (sx,sy),(cx,cy)=src,dst; dx,dy=cx-sx,cy-sy; L=math.hypot(dx,dy); nx,ny=-dy/L,dx/L
    out=[]
    for i in range(n):
        t=(i-(n-1)/2)/((n-1)/2)
        x1,y1=sx+nx*t*8,sy+ny*t*8; x2,y2=cx+nx*t*spread,cy+ny*t*spread
        s=0.30+0.25*((i*37)%7)/7
        out.append(f'<line x1="{x1+(x2-x1)*s:.1f}" y1="{y1+(y2-y1)*s:.1f}" x2="{x1+(x2-x1)*(s+0.35):.1f}" y2="{y1+(y2-y1)*(s+0.35):.1f}"/>')
    return f'<g clip-path="url(#{clip})" stroke="{HATCH}" stroke-width="5" stroke-linecap="round" filter="url(#wob)">{"".join(out)}</g>'
BAT=("M0,-0.16 L-0.06,-0.36 L-0.10,-0.14 Q-0.26,-0.09 -0.36,-0.22 Q-0.66,-0.16 -1.06,-0.44 "
     "Q-0.86,-0.12 -0.92,0.16 Q-0.74,0.00 -0.58,0.16 Q-0.46,0.02 -0.30,0.22 Q-0.18,0.10 -0.10,0.32 L0,0.50 "
     "L0.10,0.32 Q0.18,0.10 0.30,0.22 Q0.46,0.02 0.58,0.16 Q0.74,0.00 0.92,0.16 Q0.86,-0.12 1.06,-0.44 "
     "Q0.66,-0.16 0.36,-0.22 Q0.26,-0.09 0.09,-0.13 L0.05,-0.30 Z")
HAND=("M-0.15,-0.20 L-0.16,-0.82 Q-0.15,-1.00 0.01,-1.00 Q0.17,-0.99 0.16,-0.82 L0.16,-0.20 "
      "Q0.27,-0.33 0.38,-0.20 Q0.50,-0.27 0.58,-0.12 Q0.68,-0.05 0.64,0.12 Q0.62,0.38 0.42,0.50 "
      "L0.34,0.62 L0.36,1.05 L-0.34,1.05 L-0.32,0.62 Q-0.62,0.52 -0.66,0.22 Q-0.70,-0.02 -0.56,-0.14 "
      "Q-0.46,-0.32 -0.30,-0.24 Q-0.20,-0.30 -0.15,-0.20 Z")
HAND_LINES="M0.16,-0.16 Q0.27,-0.06 0.38,-0.15 M0.39,-0.14 Q0.49,-0.05 0.57,-0.08 M-0.15,-0.16 Q-0.22,-0.08 -0.30,-0.19 M-0.55,0.12 Q-0.25,0.02 0.10,0.16"
# big signal
b1,s1,c1=beam((100,1085),(220,1075),(370,280),205)
b2,s2,c2=beam((752,1005),(792,1018),(700,600),150)
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="4500" height="5400">
<defs>
 <filter id="wob" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves="2" seed="3"/><feDisplacementMap in="SourceGraphic" scale="3"/></filter>
 <filter id="wob2" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves="2" seed="11"/><feDisplacementMap in="SourceGraphic" scale="4"/></filter>
 <filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.22" numOctaves="2" seed="5" result="n"/>
   <feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -4 3.25" result="m"/><feComposite in="SourceGraphic" in2="m" operator="in"/></filter>
 <clipPath id="disc1"><ellipse cx="370" cy="280" rx="207" ry="193" transform="rotate(-8 370 280)"/></clipPath><clipPath id="cb1"><path d="{b1}"/></clipPath><clipPath id="cb2"><path d="{b2}"/></clipPath>
</defs>
{halftone((100,1085),(220,1075),(370,280),205,11,3.9,"cb1")}{edges(b1)}{halftone((752,1005),(792,1018),(700,600),150,11,3.9,"cb2")}{edges(b2)}
<g filter="url(#grain)">
 <!-- beams -->
 
 
 <!-- big disc + bat -->
 <ellipse cx="370" cy="280" rx="210" ry="196" transform="rotate(-8 370 280)" fill="{DISC}" filter="url(#wob)"/>
 <g clip-path="url(#disc1)"><path d="{BAT}" transform="translate(370 286) rotate(-8) scale(205 265)" fill="{INK}" filter="url(#wob)"/></g>
 <!-- small wonky disc + finger -->
 <ellipse cx="700" cy="600" rx="154" ry="146" transform="rotate(12 700 600)" fill="{DISC}" filter="url(#wob2)"/>
 <path d="{HAND}" transform="translate(706 612) rotate(9) scale(118)" fill="{INK}" filter="url(#wob2)"/>
 <path d="{HAND_LINES}" transform="translate(706 612) rotate(9) scale(118)" fill="none" stroke="{DISC}" stroke-width="0.035" stroke-linecap="round" filter="url(#wob2)"/>
 <!-- searchlight (big source) -->
 <g transform="translate(0 -65)" filter="url(#wob)" stroke="{INK}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round">
  <path d="M60,1185 L250,1185" />
  <path d="M110,1182 L145,1110 M210,1182 L170,1110"/>
  <ellipse cx="157" cy="1128" rx="78" ry="40" transform="rotate(-22 157 1128)" fill="#BDBDBD"/>
  <ellipse cx="155" cy="1146" rx="60" ry="22" transform="rotate(-22 155 1146)" fill="{BEAM}"/>
 </g>
 <!-- tiny desk lamp (small source) -->
 <g transform="translate(0 -60)" filter="url(#wob2)" stroke="{INK}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
  <path d="M752,1060 L812,1086 L838,1140 L742,1098 Z" fill="{YEL}"/>
  <path d="M790,1118 L790,1175 M760,1180 L822,1180"/>
  <path d="M822,1178 C870,1180 860,1150 900,1160 S930,1185 960,1170" fill="none"/>
 </g>
 <!-- comic pride marks round the small signal -->
 <g stroke="{DISC}" stroke-width="7" stroke-linecap="round" filter="url(#wob2)">
  <path d="M880,520 L925,495 M893,590 L945,585 M865,455 L885,415"/>
 </g>
</g>
</svg>'''
open("signal.svg","w").write(svg)
open("signal.html","w").write(f'<html><body style="margin:0;background:transparent">{svg}</body></html>')
