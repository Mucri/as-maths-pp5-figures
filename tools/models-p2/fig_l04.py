import sys; sys.path.insert(0,'/home/claude/work')
from figs import *
OUT='/home/claude/as-maths-pp2-figures/p2-lesson04-factor-remainder-theorems/'
M='−'
f_=lambda x:2*x**3+3*x**2-11*x-6
# 4.1 remainder = f(a)
f=Fig(640,540)
legend(f,60,34,[(BLUE,"y = 2x³ + 3x² "+M+" 11x "+M+" 6",None)])
f.text(60,68,"f(1) = "+M+"12: the remainder when f(x) is divided by (x "+M+" 1)",17,RED,"start")
f.text(60,94,"f("+M+"2) = 12: the remainder when f(x) is divided by (x + 2)",17,GREEN,"start")
ax=Axes(f,(60,130,540,380),(-3.6,2.6),(-16,20))
ax.grid(range(-3,3),range(-15,21,5))
ax.axes(xticks=[-3,-2,-1,1,2],yticks=[-15,-10,-5,5,10,15,20])
ax.func(f_,BLUE,4.5)
ax.line(1,0,1,-12,RED,2.5,'7,5'); ax.dot(1,-12,RED); ax.label(1,-12,"(1, "+M+"12)",dx=14,dy=8,color=RED,anchor="start")
ax.line(-2,0,-2,12,GREEN,2.5,'7,5'); ax.dot(-2,12,GREEN); ax.label(-2,12,"("+M+"2, 12)",dx=-14,dy=-8,color=GREEN,anchor="end")
f.save(OUT+'fig4-1-remainder-value.png')
# 4.2 roots
f=Fig(640,500)
legend(f,60,34,[(BLUE,"y = (x "+M+" 2)(2x + 1)(x + 3)",None)])
f.text(60,68,"f(x) = 0 at x = "+M+"3, x = "+M+"1/2 and x = 2",17,RED,"start")
ax=Axes(f,(60,100,540,370),(-3.6,2.6),(-16,20))
ax.grid(range(-3,3),range(-15,21,5))
ax.axes(xticks=[-3,-2,-1,1,2],yticks=[-15,-10,-5,5,10,15,20])
ax.func(f_,BLUE,4.5)
for r in (-3,-0.5,2): ax.dot(r,0,RED)
ax.dot(0,-6,ORANGE); ax.label(0,-6,"(0, "+M+"6)",dx=12,dy=24,color=ORANGE,anchor="start")
f.save(OUT+'fig4-2-roots.png')
print('ok')
