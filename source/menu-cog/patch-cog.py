"""python3 patch-cog.py <site> [undo]: the tab at the right edge shows a cog while the menu is shut, and the arrow while it is open. Edits index.html (style only)."""
import sys,math
f=sys.argv[1]+'/index.html';s=open(f,encoding='utf8').read()
def cog(n=8,ro=10,ri=7.4):
    p=[]
    for i in range(n):
        a=2*math.pi*i/n-math.pi/2
        for r,d in((ri,-.27),(ro,-.17),(ro,.17),(ri,.27)): p.append('%.2f %.2f'%(12+r*math.cos(a+d),12+r*math.sin(a+d)))
    return 'M'+'L'.join(p)+'zM12 8.8a3.2 3.2 0 1 1 0 6.4 3.2 3.2 0 0 1 0-6.4z'
A="""#tools #tm{--i:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='1.9' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M15.500 5l-7 7 7 7'/%3E%3C/svg%3E")}#tools #tm::before{margin-left:16px;"""
B='.tm '+A.replace('#tools #tm::before{margin-left:16px;','')+A.split(')}')[0].replace('M15.500 5l-7 7 7 7',cog()).replace("stroke-width='1.9'","stroke-width='1.7'")+')}#tools #tm::before{width:24px;height:24px;margin-left:14px;'
if len(sys.argv)>2: A,B=B,A
assert s.count(A)==1,'line not found, nothing changed'
open(f,'w',encoding='utf8').write(s.replace(A,B));print('undone' if len(sys.argv)>2 else 'done')
