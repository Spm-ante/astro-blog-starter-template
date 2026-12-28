// Orthographic z-buffer and visible edges. u,v in pixels, d = depth (small = near).
#include <math.h>
#include <stdlib.h>
static double PX=.004; void satt(double p){PX=p;}
void rast(int n,const double*T,int W,int H,float*z,int*id){
  for(int t=0;t<n;t++){const double*a=T+9*t; double x0=a[0],y0=a[1],x1=a[3],y1=a[4],x2=a[6],y2=a[7]; double D=(x1-x0)*(y2-y0)-(x2-x0)*(y1-y0); if(fabs(D)<1e-9)continue;
    int X0=(int)floor(fmin(x0,fmin(x1,x2))),X1=(int)ceil(fmax(x0,fmax(x1,x2))),Y0=(int)floor(fmin(y0,fmin(y1,y2))),Y1=(int)ceil(fmax(y0,fmax(y1,y2)));
    if(X0<0)X0=0; if(Y0<0)Y0=0; if(X1>W-1)X1=W-1; if(Y1>H-1)Y1=H-1;
    for(int y=Y0;y<=Y1;y++){double py=y+.5; for(int x=X0;x<=X1;x++){double px=x+.5; double l1=((px-x0)*(y2-y0)-(x2-x0)*(py-y0))/D,l2=((x1-x0)*(py-y0)-(px-x0)*(y1-y0))/D; if(l1<-1e-7||l2<-1e-7||l1+l2>1+1e-7)continue; float d=(float)(a[2]+l1*(a[5]-a[2])+l2*(a[8]-a[2])); long k=(long)y*W+x; if(d<z[k]){z[k]=d;id[k]=t;}}}}
}
// plane per triangle: d = P[0]*u + P[1]*v + P[2]; mat = material, obj = smooth body (or -1)
static int samma(int a,int b,double u,double v,const double*P,const int*mat,const int*obj,double tol){
  if(a==b)return 1; if(a<0||b<0)return 0; if(obj[a]>=0&&obj[a]==obj[b])return 1; if(mat[a]!=mat[b])return 0;
  double da=P[3*a]*u+P[3*a+1]*v+P[3*a+2],db=P[3*b]*u+P[3*b+1]*v+P[3*b+2]; if(fabs(da-db)>tol)return 0; double au=P[3*a]/PX,av=P[3*a+1]/PX,bu=P[3*b]/PX,bv=P[3*b+1]/PX; return (au*bu+av*bv+1)/sqrt((au*au+av*av+1)*(bu*bu+bv*bv+1))>.9995;}
int kanter(int n,const double*E,int W,int H,const int*id,const double*P,const int*mat,const int*obj,double tol,double*ut,int max){
  int m=0; for(int e=0;e<n;e++){const double*a=E+6*e; double dx=a[3]-a[0],dy=a[4]-a[1],L=sqrt(dx*dx+dy*dy); if(L<.8)continue; int k=(int)ceil(L); double nx=-dy/L*1.15,ny=dx/L*1.15; int pa=0; double s0=0;
    for(int i=0;i<=k;i++){double t=(i+.5)/k; int ok=0; if(i<k){double u=a[0]+dx*t,v=a[1]+dy*t,d=a[2]+(a[5]-a[2])*t; int I[2]; for(int s=0;s<2;s++){int x=(int)floor(u+(s?-nx:nx)),y=(int)floor(v+(s?-ny:ny)); I[s]=(x<0||y<0||x>=W||y>=H)?-1:id[(long)y*W+x];}
        int syn=0; for(int s=0;s<2;s++){if(I[s]<0){syn=1;continue;} double q=P[3*I[s]]*u+P[3*I[s]+1]*v+P[3*I[s]+2]; if(d<=q+tol)syn=1;}
        ok=syn&&!samma(I[0],I[1],u,v,P,mat,obj,tol);}
      if(ok&&!pa){pa=1;s0=(double)i/k;} if(!ok&&pa){pa=0; double s1=(double)i/k; if((s1-s0)*L>=2.0){if(m>=max)return m; ut[4*m]=a[0]+dx*s0;ut[4*m+1]=a[1]+dy*s0;ut[4*m+2]=a[0]+dx*s1;ut[4*m+3]=a[1]+dy*s1;m++;}}}}
  return m;}
