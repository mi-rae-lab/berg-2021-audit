# Independent library cross-checks of fixed-input tails, quantiles and power.
cat(R.version.string, "\n")
rational <- function(x) {
  vapply(strsplit(as.character(x), "/", fixed=TRUE),
         function(parts) as.numeric(parts[1])/if(length(parts)>1) as.numeric(parts[2]) else 1,
         numeric(1))
}
x <- read.csv("results/tails.csv",check.names=FALSE)
e <- abs(pf(rational(x$F), x$d, x$v, lower.tail=FALSE) - x$lower)
stopifnot(nrow(x)==66, max(e)<1e-13)
cat(nrow(x),"tails, maximum absolute difference",max(e),"\n")
q <- read.csv("results/critical.csv")
err <- abs(qf(rational(q$alpha), q$d, q$v,lower.tail=FALSE) - q$estimate)
stopifnot(nrow(q)==21,max(err)<1e-11)
cat(nrow(q),"critical values, maximum absolute difference",max(err),"\n")
s <- read.csv("results/power.csv")
crit <- qt(.025/s$family,s$n-1,lower.tail=FALSE)
ncp <- sqrt(s$n)*s$minimum_dz
actual <- pt(-crit,s$n-1,ncp)+pt(crit,s$n-1,ncp,lower.tail=FALSE)
stopifnot(nrow(s)==24,max(abs(actual-s$power))<1e-9)
cat(nrow(s),"power targets, maximum absolute difference",max(abs(actual-s$power)),"\n")
