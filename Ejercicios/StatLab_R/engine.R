modules <- c('Estadística descriptiva','Variables aleatorias','Líneas de espera','Inventarios','Pruebas paramétricas','Pruebas no paramétricas')
subtopics <- c('4.1','4.2','4.3.1','4.3.2','4.4.1','4.4.2')
fields <- list(
 list(datos=c('Datos separados por coma','12,15,14,17,12,20,15')),
 list(a=c('Mínimo a','5'),b=c('Máximo b','15'),n=c('Observaciones','100'),conf=c('Confianza (0–1)','0.95'),e=c('Error tolerable','0.5'),semilla=c('Semilla','42')),
 list(lam=c('Llegadas por hora λ','12'),mu=c('Servicios por hora μ','18'),n=c('Clientes simulados','5000'),semilla=c('Semilla','42')),
 list(D=c('Demanda anual','4800'),S=c('Costo por pedido','100'),H=c('Costo anual por unidad','18'),L=c('Plazo de entrega (días)','4'),dias=c('Días de simulación','60'),semilla=c('Semilla','42')),
 list(A=c('Muestra A','8,10,9,11,12,10'),B=c('Muestra B','7,8,9,7,10,8'),C=c('Muestra C','12,14,13,15,12,13'),mu0=c('Media de referencia','9'),X=c('X de regresión','1,2,3,4,5,6'),Y=c('Y de regresión','4,7,9,12,14,18'),alpha=c('Significancia α','0.05')),
 list(obs=c('Frecuencias observadas','24,16,19,21,20'),esp=c('Frecuencias esperadas','20,20,20,20,20'),datos=c('Muestra continua uniforme','0.04,0.16,0.21,0.34,0.49,0.55,0.68,0.75,0.82,0.97'),a=c('Mínimo teórico a','0'),b=c('Máximo teórico b','1'),alpha=c('Significancia α','0.05')))
defaults <- function(i) lapply(fields[[i]],function(v) v[[2]])
solve <- function(i,d) {
 rows <- data.frame(Metodo=character(),Formula=character(),Resultado=numeric(),Unidad=character(),stringsAsFactors=FALSE)
 add <- function(k,f,v,u='') rows <<- rbind(rows,data.frame(Metodo=k,Formula=f,Resultado=as.numeric(v),Unidad=u,stringsAsFactors=FALSE))
 num <- function(k) { v<-suppressWarnings(as.numeric(d[[k]])); if(length(v)!=1 || !is.finite(v)) stop(paste(k,': valor numérico finito requerido')); v }
 integer <- function(k,lo,hi) { v<-num(k); if(v!=floor(v)||v<lo||v>hi) stop(paste(k,': entero entre',lo,'y',hi)); as.integer(v) }
 arr <- function(k) { s<-trimws(d[[k]]); x<-suppressWarnings(as.numeric(strsplit(s,'[,;[:space:]]+')[[1]])); if(length(x)<2||length(x)>10000||any(!is.finite(x))) stop(paste(k,': se requieren 2 a 10000 datos finitos')); x }
 seed <- function() set.seed(integer('semilla',0,2147483647))
 alpha <- function(){ a<-num('alpha'); if(a<=0||a>=1) stop('α debe estar entre 0 y 1'); a }
 decision <- function(p,a) sprintf('p=%.6g: %s',p,if(p<a) 'se rechaza H0' else 'no se rechaza H0')
 if(i==1){
  x<-arr('datos'); m<-mean(x); v<-var(x); s<-sd(x)
  add('Media','Σx/n',m);add('Varianza muestral','Σ(x−media)²/(n−1)',v);add('Desviación estándar','√s²',s)
  note<-sprintf('n=%d; Σx=%.6g; Σ(x−media)²=%.6g.\n\nLa desviación estándar mide dispersión en las unidades originales.',length(x),sum(x),sum((x-m)^2))
  chart<-list(kind='hist',x=x,title='Distribución de los datos',xlabel='Valor')
 } else if(i==2){
  a<-num('a');b<-num('b');n<-integer('n',2,100000);conf<-num('conf');e<-num('e');if(a>=b||conf<=0||conf>=1||e<=0) stop('Se requiere a < b, confianza entre 0 y 1, y error positivo')
  seed(); u<-runif(n);x<-a+(b-a)*u;m<-mean(x);s<-sd(x);t<-qt((1+conf)/2,n-1);z<-qnorm((1+conf)/2);margin<-t*s/sqrt(n)
  add('Primera variable uniforme','a+(b−a)U',x[1]);add('IC límite inferior','media−t·s/√n',m-margin);add('IC límite superior','media+t·s/√n',m+margin);add('Réplicas estimadas','ceil((z·s/e)²)',max(2,ceiling((z*s/e)^2)))
  note<-sprintf('U₁=%.6g; n=%d; media=%.6g; s=%.6g; t=%.6g; z=%.6g.\n\nIC t para observaciones independientes; réplicas aproximadas con s piloto, mínimo 2.',u[1],n,m,s,t,z)
  chart<-list(kind='hist',x=x,title='Muestra uniforme simulada',xlabel='Valor')
 } else if(i==3){
  l<-num('lam');m<-num('mu');n<-integer('n',100,100000);if(l<=0||l>=m) stop('M/M/1 estable: 0 < λ < μ')
  rho<-l/m;L<-l/(m-l);Lq<-l^2/(m*(m-l));W<-60/(m-l);Wq<-60*l/(m*(m-l))
  add('Utilización','λ/μ',rho,'proporción');add('Clientes en sistema L','λ/(μ−λ)',L,'clientes');add('Clientes en fila Lq','λ²/[μ(μ−λ)]',Lq,'clientes');add('Tiempo total W','60/(μ−λ)',W,'min');add('Tiempo en fila Wq','60λ/[μ(μ−λ)]',Wq,'min')
  seed(); arrivals<-cumsum(rexp(n,l));services<-rexp(n,m);end<-0;wait<-total<-numeric(n)
  for(j in seq_len(n)){start<-max(arrivals[j],end);end<-start+services[j];wait[j]<-60*(start-arrivals[j]);total[j]<-60*(end-arrivals[j])}
  burn<-floor(n/10);w<-wait[(burn+1):n];add('Espera simulada (extra)','promedio post calentamiento',mean(w),'min');add('Tiempo total simulado (extra)','promedio post calentamiento',mean(total[(burn+1):n]),'min')
  note<-sprintf('λ=%.6g; μ=%.6g; ρ=%.4f. %d clientes FCFS; descartados %d iniciales.\n\nLlegadas y servicios exponenciales independientes; una corrida puede diferir de la teoría.',l,m,rho,n,burn)
  chart<-list(kind='line',x=seq_along(w),y=cumsum(w)/seq_along(w),ref=Wq,title='Espera acumulada vs teoría',xlabel='Cliente post calentamiento',ylabel='Minutos')
 } else if(i==4){
  D<-num('D');S<-num('S');H<-num('H');L<-integer('L',1,365);days<-integer('dias',1,3650);if(min(D,S,H)<=0||D>36500000) stop('D, S, H positivos; D ≤ 36 500 000')
  Q<-sqrt(2*D*S/H);daily<-D/365;pr<-daily*L;cost<-D/Q*S+Q/2*H
  add('Cantidad económica EOQ','√(2DS/H)',Q,'unidades');add('Punto de reorden','(D/365)·L',pr,'unidades');add('Costo anual relevante','(D/Q)S+(Q/2)H',cost,'moneda/año')
  seed();q<-max(1,ceiling(Q));r<-ceiling(pr);stock<-q;pending<-numeric(days+L+1);hist<-numeric(days);lost<-orders<-0
  for(j in seq_len(days)){stock<-stock+pending[j];pending[j]<-0;dem<-rpois(1,daily);sold<-min(stock,dem);stock<-stock-sold;lost<-lost+dem-sold;pos<-stock+sum(pending);if(pos<=r){k<-floor((r-pos)/q)+1;pending[j+L]<-pending[j+L]+k*q;orders<-orders+k};hist[j]<-stock}
  add('Demanda no atendida (extra)','Σ ventas perdidas',lost,'unidades');add('Lotes pedidos (extra)','conteo de lotes',orders)
  note<-sprintf('d=%.6g unidades/día; Q operativo=%.0f; PR operativo=%.0f. Año de 365 días.\n\nEOQ determinista; corrida con demanda Poisson, ventas perdidas, revisión diaria y sin stock de seguridad.',daily,q,r)
  chart<-list(kind='line',x=seq_len(days),y=hist,ref=r,title='Inventario disponible al cierre',xlabel='Día',ylabel='Unidades')
 } else if(i==5){
  A<-arr('A');B<-arr('B');C<-arr('C');X<-arr('X');Y<-arr('Y');a<-alpha();mu<-num('mu0')
  if(any(vapply(list(A,B,C,X,Y),var,numeric(1))<=0)||length(X)!=length(Y)||length(X)<3) stop('Muestras no constantes; X e Y de igual longitud y mínimo 3 datos')
  t1<-t.test(A,mu=mu);t2<-t.test(A,B,var.equal=FALSE);df<-data.frame(y=c(A,B,C),grupo=factor(rep(c('A','B','C'),c(length(A),length(B),length(C)))))
  av<-summary(aov(y~grupo,data=df))[[1]];reg<-lm(Y~X);co<-coef(reg);rs<-summary(reg)
  add('t Student','(media A−μ₀)/(sA/√nA)',t1$statistic);add('t Welch','(media A−media B)/√(sA²/nA+sB²/nB)',t2$statistic);add('ANOVA F','MS entre/MS dentro',av[1,'F value']);add('Regresión pendiente β₁','Σ(x−x̄)(y−ȳ)/Σ(x−x̄)²',co[2]);add('Regresión intercepto β₀','ȳ−β₁x̄',co[1])
  note<-paste(sprintf('A: n=%d, media=%.6g, s=%.6g; B: media=%.6g; C: media=%.6g.',length(A),mean(A),sd(A),mean(B),mean(C)),paste('Student:',decision(t1$p.value,a),'| Welch:',decision(t2$p.value,a),'| ANOVA:',decision(av[1,'Pr(>F)'],a)),sprintf('Recta: y=%.6g + %.6g x; R²=%.6g; pendiente: %s.',co[1],co[2],rs$r.squared,decision(rs$coefficients[2,4],a)),'Supuestos: independencia, normalidad aproximada y homocedasticidad para ANOVA. No rechazar H0 no demuestra equivalencia.',sep='\n\n')
  chart<-list(kind='scatter',x=X,y=Y,fit=as.numeric(fitted(reg)),title='Regresión lineal',xlabel='X',ylabel='Y')
 } else if(i==6){
  o<-arr('obs');e<-arr('esp');x<-arr('datos');a<-num('a');b<-num('b');sig<-alpha()
  if(length(o)!=length(e)||any(o<0)||any(o!=floor(o))||any(e<5)||abs(sum(o)-sum(e))>1e-9*max(sum(o),sum(e))) stop('Frecuencias: misma longitud y total; observadas enteras no negativas, esperadas ≥ 5')
  if(a>=b||any(x<a|x>b)||anyDuplicated(x)) stop('KS: a < b y muestra continua sin empates dentro del intervalo')
  chi<-chisq.test(o,p=e/sum(e));ks<-ks.test(x,'punif',min=a,max=b);xx<-sort(x)
  add('Chi-cuadrada χ²','Σ(O−E)²/E',chi$statistic);add('Kolmogorov-Smirnov D','sup |Fn(x)−F0(x)|',ks$statistic)
  note<-paste(sprintf('χ²: gl=%d, %s. KS: n=%d, %s.',length(o)-1,decision(chi$p.value,sig),length(x),decision(ks$p.value,sig)),'H0: frecuencias esperadas / distribución uniforme continua con límites fijados antes de observar los datos. No rechazar H0 no demuestra equivalencia.',sep='\n\n')
  chart<-list(kind='cdf',x=xx,y=seq_along(xx)/length(xx),a=a,b=b,title='Distribución empírica vs uniforme',xlabel='Valor',ylabel='F(x)')
 } else stop('Módulo desconocido')
 if(any(!is.finite(rows$Resultado))) stop('Resultado no finito: revise la escala de los datos')
 list(rows=rows,note=note,chart=chart)
}
