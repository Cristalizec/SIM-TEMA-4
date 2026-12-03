source('engine.R')
for(i in seq_along(modules)){r<-solve(i,defaults(i));stopifnot(nrow(r$rows)>0,nchar(r$note)>0)}
r<-solve(1,list(datos='4,6,5,8,7'));stopifnot(abs(r$rows$Resultado[1]-6)<1e-10,abs(r$rows$Resultado[2]-2.5)<1e-10)
d<-defaults(3);d$lam<-'10';d$mu<-'15';r<-solve(3,d);stopifnot(abs(r$rows$Resultado[4]-12)<1e-10,abs(r$rows$Resultado[5]-8)<1e-10)
d$mu<-'5';stopifnot(inherits(try(solve(3,d),silent=TRUE),'try-error'))
cat('Pruebas del motor completadas.\n')
