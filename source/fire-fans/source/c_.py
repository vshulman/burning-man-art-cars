from st import sheet
pre="S_.at=[[0,0,-1.57],[40,0,0],[80,0,0]];S_.who=[5,4,2];0"
go=lambda t,v:f"(()=>{{const t={t};S_.shared.uTime.value=t-1.2;for(let i=0;i<30;i++)S_.tick(.04);const a=S_.F[0],c=S_.l.fans.st[0].c;S_.draw({v});return 0}})()"
h=lambda d,dx,dy,dz,f:f"[c[{d}].x+{dx},c[{d}].y+{dy},c[{d}].z+{dz},c[{d}].x,c[{d}].y-.1,c[{d}].z,{f}]"
if __name__=="__main__": sheet('/root/work/out/c.jpg',[go(5.5,h(0,.1,-.2,1.3,34)),go(5.5,h(1,-.6,-.1,1.1,34)),go(13.5,h(0,.1,0,1.2,38)),go(22,h(0,.3,0,1.3,38))],'n=1',cols=4,pre=pre)
