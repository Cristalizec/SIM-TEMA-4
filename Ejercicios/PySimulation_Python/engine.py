"""Motor de cálculo. Los módulos no dependen de la interfaz gráfica."""
import math, re
import numpy as np
from scipy import stats

MODULES = [
 ('01 · Estadística descriptiva', '4.1', [('datos','Datos separados por coma','4,6,5,8,7')]),
 ('02 · Variables aleatorias', '4.2', [('a','Mínimo a','3'),('b','Máximo b','10'),('n','Número de observaciones','100'),('conf','Confianza (0–1)','0.95'),('e','Error máximo tolerable','0.5'),('semilla','Semilla','42')]),
 ('03 · Líneas de espera', '4.3.1', [('lam','Llegadas por hora λ','10'),('mu','Servicios por hora μ','15'),('n','Clientes simulados','5000'),('semilla','Semilla','42')]),
 ('04 · Inventarios', '4.3.2', [('D','Demanda anual D','3600'),('S','Costo por pedido S','120'),('H','Costo anual por unidad H','20'),('L','Plazo de entrega (días)','3'),('dias','Días de simulación','60'),('semilla','Semilla','42')]),
 ('05 · Pruebas paramétricas', '4.4.1', [('A','Muestra A','12,14,13,15,16,14'),('B','Muestra B','10,12,11,13,12,10'),('C','Muestra C','14,16,17,15,18,16'),('mu0','Media de referencia','13'),('X','X de regresión','1,2,3,4,5,6'),('Y','Y de regresión','3,5,6,8,9,12'),('alpha','Significancia α','0.05')]),
 ('06 · Pruebas no paramétricas', '4.4.2', [('obs','Frecuencias observadas','18,22,25,15,20'),('esp','Frecuencias esperadas','20,20,20,20,20'),('datos','Muestra continua uniforme','0.05,0.13,0.23,0.36,0.45,0.57,0.64,0.76,0.88,0.96'),('a','Mínimo teórico a','0'),('b','Máximo teórico b','1'),('alpha','Significancia α','0.05')])]

def defaults(i): return {k:v for k,_,v in MODULES[i][2]}
def solve(i, d):
    rows=[]; note=[]; chart={}
    def add(k,f,v,u=''): rows.append((k,f,float(v),u))
    def num(k):
        v=float(d[k]);
        if not math.isfinite(v): raise ValueError(f'{k}: valor no finito')
        return v
    def integer(k,lo,hi):
        v=num(k)
        if v!=int(v) or not lo<=v<=hi: raise ValueError(f'{k}: entero entre {lo} y {hi}')
        return int(v)
    def arr(k,minn=2):
        x=np.array([float(s) for s in re.split(r'[,;\s]+',d[k].strip()) if s])
        if not minn<=len(x)<=10000 or not np.all(np.isfinite(x)): raise ValueError(f'{k}: se requieren {minn} a 10000 datos finitos')
        return x
    def rng(): return np.random.default_rng(integer('semilla',0,2147483647))
    def alpha():
        a=num('alpha');
        if not 0<a<1: raise ValueError('α debe estar entre 0 y 1')
        return a
    def decision(p,a): return f'p = {p:.6g}: '+('se rechaza H0' if p<a else 'no se rechaza H0')
    if i==0:
        x=arr('datos'); m=x.mean(); v=x.var(ddof=1); s=x.std(ddof=1)
        add('Media','Σx / n',m); add('Varianza muestral','Σ(x − media)² / (n − 1)',v); add('Desviación estándar','√s²',s)
        note=[f'n = {len(x)}; Σx = {x.sum():.6g}; Σ(x − media)² = {((x-m)**2).sum():.6g}.', 'La desviación mide la dispersión en las unidades originales.']
        chart=dict(kind='hist',x=x,title='Distribución de los datos',xlabel='Valor')
    elif i==1:
        a,b=num('a'),num('b'); n=integer('n',2,100000); conf,e=num('conf'),num('e')
        if not a<b or not 0<conf<1 or e<=0: raise ValueError('Se requiere a < b, confianza entre 0 y 1 y error positivo')
        u=rng().random(n); x=a+(b-a)*u; m=x.mean(); s=x.std(ddof=1); t=stats.t.ppf((1+conf)/2,n-1); z=stats.norm.ppf((1+conf)/2); margin=t*s/math.sqrt(n); reps=max(2,math.ceil((z*s/e)**2))
        add('Primera variable uniforme','a + (b − a)U',x[0]); add('IC límite inferior','media − t·s/√n',m-margin); add('IC límite superior','media + t·s/√n',m+margin); add('Réplicas estimadas','ceil((z·s/e)²)',reps)
        note=[f'U₁={u[0]:.6g}; n={n}; media={m:.6g}; s={s:.6g}; t={t:.6g}; z={z:.6g}.', 'IC t para observaciones independientes; tamaño de muestra aproximado con s piloto (mínimo 2).']
        chart=dict(kind='hist',x=x,title='Muestra uniforme simulada',xlabel='Valor')
    elif i==2:
        l,m=num('lam'),num('mu'); n=integer('n',100,100000)
        if not 0<l<m: raise ValueError('M/M/1 estable: 0 < λ < μ')
        rho=l/m; L=l/(m-l); Lq=l*l/(m*(m-l)); W=1/(m-l); Wq=l/(m*(m-l))
        for k,f,v,u in [('Utilización','λ/μ',rho,'proporción'),('Clientes en sistema L','λ/(μ−λ)',L,'clientes'),('Clientes en fila Lq','λ²/[μ(μ−λ)]',Lq,'clientes'),('Tiempo total W','1/(μ−λ)',W*60,'min'),('Tiempo en fila Wq','λ/[μ(μ−λ)]',Wq*60,'min')]: add(k,f+(' × 60' if u=='min' else ''),v,u)
        r=rng(); arrivals=np.cumsum(r.exponential(1/l,n)); services=r.exponential(1/m,n); end=0.; waits=[]; totals=[]
        for at,st in zip(arrivals,services):
            start=max(at,end); end=start+st; waits.append((start-at)*60); totals.append((end-at)*60)
        burn=n//10; w=np.array(waits[burn:]); total=np.array(totals[burn:]); add('Espera simulada (extra)','promedio después del calentamiento',w.mean(),'min'); add('Tiempo total simulado (extra)','promedio después del calentamiento',total.mean(),'min')
        note=[f'λ={l}, μ={m}; ρ={rho:.4f}; {n} clientes FCFS; descartados {burn} iniciales.', 'Llegadas y servicios exponenciales independientes. Una corrida puede diferir de la teoría, especialmente cerca de saturación.']
        chart=dict(kind='line',x=np.arange(1,len(w)+1),y=np.cumsum(w)/np.arange(1,len(w)+1),ref=Wq*60,title='Espera media acumulada vs teoría',xlabel='Cliente después de calentamiento',ylabel='min')
    elif i==3:
        D,S,H,L=num('D'),num('S'),num('H'),integer('L',1,365); days=integer('dias',1,3650)
        if min(D,S,H)<=0 or D>3.65e7: raise ValueError('D, S y H positivos; D ≤ 36 500 000')
        q=math.sqrt(2*D*S/H); daily=D/365; pr=daily*L; cost=D/q*S+q/2*H
        add('Cantidad económica EOQ','√(2DS/H)',q,'unidades'); add('Punto de reorden','(D/365)·L',pr,'unidades'); add('Costo anual relevante','(D/Q)S + (Q/2)H',cost,'moneda/año')
        r=rng(); Q=max(1,math.ceil(q)); R=math.ceil(pr); stock=Q; pending=[]; hist=[]; lost=0; orders=0
        for day in range(1,days+1):
            stock+=sum(v for due,v in pending if due==day); pending=[(due,v) for due,v in pending if due>day]; demand=int(r.poisson(daily)); sold=min(stock,demand); stock-=sold; lost+=demand-sold
            pos=stock+sum(v for _,v in pending)
            if pos<=R:
                k=(R-pos)//Q+1; pending.append((day+L,k*Q)); orders+=k
            hist.append(stock)
        add('Demanda no atendida (extra)','Σ ventas perdidas',lost,'unidades'); add('Lotes pedidos (extra)','conteo de lotes',orders)
        note=[f'd={daily:.6g} unidades/día; Q operativo={Q}; PR operativo={R}; año de 365 días.', 'EOQ teórico determinista; corrida con demanda Poisson, ventas perdidas, reposición al inicio del día y revisión al cierre. Sin stock de seguridad.']
        chart=dict(kind='line',x=np.arange(1,days+1),y=hist,ref=R,title='Inventario disponible al cierre',xlabel='Día',ylabel='Unidades')
    elif i==4:
        A,B,C,X,Y=[arr(k) for k in ('A','B','C','X','Y')]; a=alpha(); mu=num('mu0')
        if any(v.var(ddof=1)<=0 for v in (A,B,C,X,Y)) or len(X)!=len(Y) or len(X)<3: raise ValueError('Muestras no constantes; X e Y de igual longitud y mínimo 3 datos')
        t1,p1=stats.ttest_1samp(A,mu); t2,p2=stats.ttest_ind(A,B,equal_var=False); f,pf=stats.f_oneway(A,B,C); reg=stats.linregress(X,Y)
        add('t Student','(media A − μ₀)/(sA/√nA)',t1); add('t Welch','(media A − media B)/√(sA²/nA + sB²/nB)',t2); add('ANOVA F','MS entre / MS dentro',f); add('Regresión pendiente β₁','Σ(x−x̄)(y−ȳ)/Σ(x−x̄)²',reg.slope); add('Regresión intercepto β₀','ȳ − β₁x̄',reg.intercept)
        note=[f'A: n={len(A)}, media={A.mean():.6g}, s={A.std(ddof=1):.6g}; B: n={len(B)}, media={B.mean():.6g}, s={B.std(ddof=1):.6g}; C: media={C.mean():.6g}.',f'Student: {decision(p1,a)}; Welch: {decision(p2,a)}; ANOVA: {decision(pf,a)}.',f'Recta: y = {reg.intercept:.6g} + {reg.slope:.6g}x; R²={reg.rvalue**2:.6g}; pendiente: {decision(reg.pvalue,a)}.', 'Supuestos: independencia, normalidad aproximada de grupos/residuos; ANOVA clásico requiere homocedasticidad. No rechazar H0 no prueba equivalencia.']
        chart=dict(kind='scatter',x=X,y=Y,fit=reg.intercept+reg.slope*X,title='Regresión lineal',xlabel='X',ylabel='Y')
    elif i==5:
        o,e,x=arr('obs'),arr('esp'),arr('datos'); a,b=num('a'),num('b'); sig=alpha()
        if len(o)!=len(e) or np.any(o<0) or np.any(o!=np.floor(o)) or np.any(e<5) or not math.isclose(o.sum(),e.sum(),rel_tol=1e-9): raise ValueError('Frecuencias: misma longitud y total; observadas enteras no negativas, esperadas ≥ 5')
        if not a<b or np.any(x<a) or np.any(x>b) or len(np.unique(x))!=len(x): raise ValueError('KS: a < b y muestra continua sin empates dentro del intervalo')
        chi,p=stats.chisquare(o,e); ks,pk=stats.kstest(x,'uniform',args=(a,b-a),method='auto'); xx=np.sort(x)
        add('Chi-cuadrada χ²','Σ(O−E)²/E',chi); add('Kolmogorov-Smirnov D','sup |Fn(x)−F0(x)|',ks)
        note=[f'χ²: gl={len(o)-1}, {decision(p,sig)}. KS: n={len(x)}, {decision(pk,sig)}.', 'H0: frecuencias esperadas especificadas / distribución uniforme continua con límites fijados antes de observar datos. No rechazar H0 no demuestra equivalencia.']
        chart=dict(kind='cdf',x=xx,y=np.arange(1,len(xx)+1)/len(xx),a=a,b=b,title='Distribución empírica vs uniforme',xlabel='Valor',ylabel='F(x)')
    else: raise ValueError('Módulo desconocido')
    if not all(math.isfinite(r[2]) for r in rows): raise ValueError('Resultado no finito: revise la escala de los datos')
    return rows,'\n\n'.join(note),chart
