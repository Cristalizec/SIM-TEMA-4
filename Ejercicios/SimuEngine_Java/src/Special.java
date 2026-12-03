/** Funciones de distribución numéricas sin dependencias. Lanczos, fracciones continuas y bisección. */
final class Special {
    private static final double[] C={676.5203681218851,-1259.1392167224028,771.3234287776531,-176.6150291621406,12.507343278686905,-0.13857109526572012,9.984369578019572e-6,1.5056327351493116e-7};
    static double logGamma(double z){if(z<.5)return Math.log(Math.PI)-Math.log(Math.sin(Math.PI*z))-logGamma(1-z);z-=1;double x=.99999999999980993;for(int i=0;i<C.length;i++)x+=C[i]/(z+i+1);double t=z+C.length-.5;return .5*Math.log(2*Math.PI)+(z+.5)*Math.log(t)-t+Math.log(x);}
    static double clamp(double x){return Math.max(0,Math.min(1,x));}
    static double nz(double x){return Math.abs(x)<1e-300?Math.copySign(1e-300,x):x;}
    static double betaCF(double a,double b,double x){double qab=a+b,qap=a+1,qam=a-1,c=1,d=1/nz(1-qab*x/qap),h=d;for(int m=1;m<=20000;m++){int m2=2*m;double aa=m*(b-m)*x/((qam+m2)*(a+m2));d=1/nz(1+aa*d);c=nz(1+aa/c);h*=d*c;aa=-(a+m)*(qab+m)*x/((a+m2)*(qap+m2));d=1/nz(1+aa*d);c=nz(1+aa/c);double delta=d*c;h*=delta;if(Math.abs(delta-1)<3e-14)return h;}throw new ArithmeticException("Beta no converge");}
    static double beta(double a,double b,double x){if(x<=0)return 0;if(x>=1)return 1;double bt=Math.exp(logGamma(a+b)-logGamma(a)-logGamma(b)+a*Math.log(x)+b*Math.log1p(-x));return clamp(x<(a+1)/(a+b+2)?bt*betaCF(a,b,x)/a:1-bt*betaCF(b,a,1-x)/b);}
    static double gammaQ(double a,double x){if(x<=0)return 1;double log=-x+a*Math.log(x)-logGamma(a);if(x<a+1){double term=1/a,sum=term,ap=a;for(int j=1;j<100000;j++){ap++;term*=x/ap;sum+=term;if(Math.abs(term)<Math.abs(sum)*3e-14)return clamp(1-sum*Math.exp(log));}}else{double b=x+1-a,c=1e300,d=1/nz(b),h=d;for(int j=1;j<100000;j++){double an=-j*(j-a);b+=2;d=1/nz(an*d+b);c=nz(b+an/c);double delta=d*c;h*=delta;if(Math.abs(delta-1)<3e-14)return clamp(Math.exp(log)*h);}}throw new ArithmeticException("Gamma no converge");}
    static double tP(double t,double df){return beta(df/2,.5,df/(df+t*t));}
    static double fP(double f,double d1,double d2){return beta(d2/2,d1/2,d2/(d2+d1*f));}
    static double tQuantile(double tail,double df){double target=2*tail,lo=0,hi=1;while(tP(hi,df)>target&&hi<1e16)hi*=2;for(int j=0;j<100;j++){double m=(lo+hi)/2;if(tP(m,df)>target)lo=m;else hi=m;}return (lo+hi)/2;}
    static double normalQuantile(double tail){double lo=0,hi=40;for(int j=0;j<100;j++){double m=(lo+hi)/2;if(.5*gammaQ(.5,m*m/2)>tail)lo=m;else hi=m;}return (lo+hi)/2;}
    // Stephens finite-n correction to limiting two-sided Kolmogorov distribution.
    static double ksP(double d,int n){double root=Math.sqrt(n),z=(root+.12+.11/root)*d;if(z<=0)return 1;if(z<.8){double cdf=0;for(int j=1;j<=1000;j++){double term=Math.exp(-Math.pow(2*j-1,2)*Math.PI*Math.PI/(8*z*z));cdf+=term;if(term<1e-15)break;}return clamp(1-Math.sqrt(2*Math.PI)/z*cdf);}double p=0;for(int j=1;j<=1000;j++){double term=2*Math.exp(-2*j*j*z*z);p+=(j%2==1?term:-term);if(term<1e-15)break;}return clamp(p);}
}
