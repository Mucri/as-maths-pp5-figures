import sys; sys.path.insert(0,'/home/claude/work')
from figs import *
OUT='/home/claude/as-maths-pp2-figures/p2-lesson01-modulus-function/'
M='−'
# Fig 1.1 number line distances
f=Fig(640,330)
ax=Axes(f,(40,0,560,300),(-5.5,5.5),(0,1))
def nl(yb):
    f.add('<line x1="30" y1="%d" x2="612" y2="%d" stroke="%s" stroke-width="2.5"/>'%(yb,yb,NAVY))
    f.add('<path d="M620,%d l-12,-6 l0,12 z" fill="%s"/>'%(yb,NAVY))
    for k in range(-5,6):
        X=ax.X(k); f.add('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="2"/>'%(X,yb-6,X,yb+6,NAVY))
        f.text(X,yb+28,("%d"%k).replace('-',M),18,"#4A5568",bold=False)
nl(110)
f.add('<line x1="%.1f" y1="82" x2="%.1f" y2="82" stroke="%s" stroke-width="7" stroke-linecap="round"/>'%(ax.X(-3),ax.X(0),RED))
f.text((ax.X(-3)+ax.X(0))/2,68,"|"+M+"3| = 3",20,RED)
f.add('<line x1="%.1f" y1="82" x2="%.1f" y2="82" stroke="%s" stroke-width="7" stroke-linecap="round"/>'%(ax.X(0),ax.X(4),BLUE))
f.text((ax.X(0)+ax.X(4))/2,68,"|4| = 4",20,BLUE)
for x,c in [(-3,RED),(0,NAVY),(4,BLUE)]:
    f.add('<circle cx="%.1f" cy="110" r="8" fill="%s"/>'%(ax.X(x),c))
nl(268)
f.add('<line x1="%.1f" y1="240" x2="%.1f" y2="240" stroke="%s" stroke-width="7" stroke-linecap="round"/>'%(ax.X(1),ax.X(5),GREEN))
f.text((ax.X(1)+ax.X(5))/2,226,"|5 "+M+" 1| = |1 "+M+" 5| = 4",20,GREEN)
for x in (1,5): f.add('<circle cx="%.1f" cy="268" r="8" fill="%s"/>'%(ax.X(x),GREEN))
f.text(320,28,"Distance from 0",20,NAVY); f.text(320,186,"Distance between two numbers",20,NAVY)
f.save(OUT+'fig1-1-distance.png')

# Fig 1.2 y=2x-3 and |2x-3|
f=Fig(640,520)
legend(f,70,34,[(GREY,"y = 2x "+M+" 3",'9,7'),(BLUE,"y = |2x "+M+" 3|",None)])
ax=Axes(f,(70,70,520,400),(-1.5,4.5),(-4.5,6.5))
ax.grid(range(-1,5),range(-4,7,2))
ax.axes(xticks=[-1,1,2,3,4],yticks=[-4,-2,2,4,6])
ax.func(lambda x:2*x-3,GREY,3,'9,7')
ax.func(lambda x:abs(2*x-3),BLUE,4.5)
for x0 in (0.3,0.9):
    ax.arrow(x0,2*x0-3,x0,-(2*x0-3)-0.25)
ax.dot(1.5,0,RED); ax.label(1.5,0,"vertex (1.5, 0)",dx=10,dy=58,color=RED,anchor="start")
ax.dot(0,3,ORANGE); ax.label(0,3,"(0, 3)",dx=12,dy=-10,color=ORANGE,anchor="start")
ax.dot(3,3,ORANGE); ax.label(3,3,"(3, 3)",dx=-12,dy=-8,color=ORANGE,anchor="end")
ax.label(0.35,-3.6,"part below the x-axis is reflected",dx=0,color=GREY,anchor="start",size=17)
f.save(OUT+'fig1-2-reflect.png')

# Fig 1.3 building 2|x+1|-4
f=Fig(640,540)
legend(f,60,34,[(GREY,"y = |x + 1|",'9,7'),(ORANGE,"y = 2|x + 1|",'14,6'),(BLUE,"y = 2|x + 1| "+M+" 4",None)],maxw=560)
ax=Axes(f,(60,100,540,400),(-4.5,2.5),(-5,5.5))
ax.grid(range(-4,3),range(-4,6,2))
ax.axes(xticks=[-4,-3,-2,-1,1,2],yticks=[-4,-2,2,4])
ax.func(lambda x:abs(x+1),GREY,3,'9,7')
ax.func(lambda x:2*abs(x+1),ORANGE,3.5,'14,6')
ax.func(lambda x:2*abs(x+1)-4,BLUE,4.5)
ax.dot(-1,-4,RED); ax.label(-1,-4,"vertex ("+M+"1, "+M+"4)",dx=-16,dy=8,color=RED,anchor="end")
ax.dot(-3,0,GREEN); ax.label(-3,0,"("+M+"3, 0)",dx=-12,dy=-12,color=GREEN,anchor="end")
ax.dot(1,0,GREEN); ax.label(1,0,"(1, 0)",dx=12,dy=26,color=GREEN,anchor="start")
ax.dot(0,-2,ORANGE); ax.label(0,-2,"(0, "+M+"2)",dx=12,dy=6,color=ORANGE,anchor="start")
f.save(OUT+'fig1-3-transform.png')

# Fig 1.4 horizontal lines y=k
f=Fig(640,500)
legend(f,60,34,[(BLUE,"y = |2x "+M+" 3|",None),(GREEN,"k = 2",'10,6'),(ORANGE,"k = 0",'10,6'),(RED,"k = "+M+"1",'10,6')],maxw=570)
ax=Axes(f,(60,80,540,380),(-1,4),(-2,5.5))
ax.grid(range(-1,5),range(-2,6))
ax.axes(xticks=[1,2,3,4],yticks=[1,2,3,4,5])
ax.func(lambda x:abs(2*x-3),BLUE,4.5)
for k,c in [(2,GREEN),(0,ORANGE),(-1,RED)]:
    ax.line(-1,k,4,k,c,3,'10,6')
ax.dot(0.5,2,GREEN); ax.dot(2.5,2,GREEN); ax.dot(1.5,0,ORANGE)
ax.label(3.95,2,"2 solutions",dx=0,dy=-10,color=GREEN,anchor="end")
ax.label(3.95,0,"1 solution",dx=0,dy=-10,color=ORANGE,anchor="end")
ax.label(3.95,-1,"no solutions",dx=0,dy=26,color=RED,anchor="end")
f.save(OUT+'fig1-4-horizontal-lines.png')

# Fig 1.5 sloping lines
f=Fig(640,560)
legend(f,60,34,[(BLUE,"y = |2x "+M+" 3|",None)],maxw=570)
legend(f,60,64,[(GREEN,"y = x/3 + 1: meets the V twice",'10,6')],maxw=570)
legend(f,60,94,[(ORANGE,"y = 3x "+M+" 2: meets it once, at (1, 1)",'10,6')],maxw=570)
legend(f,60,124,[(RED,"y = x "+M+" 3: never meets it",'10,6')],maxw=570)
ax=Axes(f,(60,165,540,360),(-1,4),(-3,5.5))
ax.grid(range(-1,5),range(-3,6))
ax.axes(xticks=[1,2,3,4],yticks=[-2,2,3,4,5])
ax.func(lambda x:abs(2*x-3),BLUE,4.5)
ax.func(lambda x:x/3+1,GREEN,3,'10,6')
ax.func(lambda x:3*x-2,ORANGE,3,'10,6')
ax.func(lambda x:x-3,RED,3,'10,6')
ax.dot(6/7,6/7/3+1,GREEN); ax.dot(2.4,1.8,GREEN); ax.dot(1,1,ORANGE)
f.save(OUT+'fig1-5-sloping-lines.png')
print('ok')
