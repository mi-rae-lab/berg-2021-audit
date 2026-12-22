line <- function(...) { cat(...) ; cat("\n") }
# Independent library cross-checks of fixed-input tails, quantiles and power.
line(R.version.string)
rational <- function(x) {
  vapply(strsplit(as.character(x), "/", fixed=TRUE),
         function(parts) as.numeric(parts[1])/if(length(parts)>1) as.numeric(parts[2]) else 1,
         numeric(1))
}
x <- read.csv("results/tails.csv",check.names=FALSE)
e <- abs(pf(rational(x$F), x$d, x$v, lower.tail=FALSE) - x$lower)
stopifnot(nrow(x)==66, max(e)<1e-13)
line(nrow(x),"tails, maximum absolute difference",max(e))
q <- read.csv("results/critical.csv")
err <- abs(qf(rational(q$alpha), q$d, q$v,lower.tail=FALSE) - q$estimate)
stopifnot(nrow(q)==21,max(err)<1e-11)
line(nrow(q),"critical values, maximum absolute difference",max(err))
s <- read.csv("results/power.csv")
crit <- qt(.025/s$family,s$n-1,lower.tail=FALSE)
ncp <- sqrt(s$n)*s$minimum_dz
actual <- pt(-crit,s$n-1,ncp)+pt(crit,s$n-1,ncp,lower.tail=FALSE)
stopifnot(nrow(s)==24,max(abs(actual-s$power))<1e-9)
line(nrow(s),"power targets, maximum absolute difference",max(abs(actual-s$power)))
# Recompute paired summaries and raw correlations from independent formulas.
mom <- read.csv("data/paired_moments.csv")
dist <- read.csv("data/distance_moments.csv")
g <- read.csv("data/bar_coordinates.csv")
pairs <- read.csv("results/paired.csv")
assoc <- read.csv("results/distance.csv", colClasses="character")
stopifnot(nrow(pairs)==12, nrow(assoc)==12, nrow(mom)==4, nrow(dist)==4)
col <- function(row, prefix, id) row[[paste0(prefix,id)]]
err <- c()
for(i in seq_len(nrow(mom))) {
  m <- mom[i,]
  d <- dist[i,]
  panel <- m$panel
  axes <- g[g$panel==panel,][1,]
  factor_y <- 100/(axes$y0-axes$y_max)
  n <- m$n
  stopifnot(panel==d$panel, n==10)
  for(j in seq_len(nrow(pairs))) {
    z <- pairs[j,]
    if(z$panel!=panel) next
    total <- col(m,"sum_y",z$low)-col(m,"sum_y",z$high)
    squares <- col(m,"sum_sq_y",z$low)+col(m,"sum_sq_y",z$high)-
        2*m[[paste0("dot_",z$low,"_",z$high)]]
    mu <- total*factor_y/n
    sdev <- sqrt((squares-total^2/n)/(n-1))*factor_y
    half <- qt(.975,n-1)*sdev/sqrt(n)
    pr <- 2*pt(-abs(mu)*sqrt(n)/sdev,n-1)
    err <- c(err,mu-z$gain,sdev-z$SD,mu-half-z$low95,mu+half-z$high95,pr-z$nominal_p)
  }
  for(j in seq_len(nrow(assoc))) {
    z <- assoc[j,]
    if(z$panel!=panel) next
    base <- switch(z$graph_condition,"12"=0,"12-8"=8,"12-10"=10)
    sy <- -m$sum_y12
    sq <- m$sum_sq_y12
    dot <- -d$dot_m_y12
    if(base>0) {
      sy <- sy+col(m,"sum_y",base)
      sq <- sq+col(m,"sum_sq_y",base)-2*m[[paste0("dot_",base,"_12")]]
      dot <- dot+col(d,"dot_m_y",base)
    }
    r <- (n*dot-sy*d$sum_m)/sqrt((n*sq-sy^2)*(n*d$sum_m2-d$sum_m^2))
    err <- c(err,r-as.numeric(z$estimated_r))
  }
}
stopifnot(length(err)==72,max(abs(err))<5.1e-9)
line("12 paired rows and 12 distance associations, maximum difference from eight-place CSV",max(abs(err)))
x <- read.csv("results/scatter.csv")
p <- 2*pt(-abs(x$r_est)*sqrt(8/(1-x$r_est^2)),8)
stopifnot(nrow(x)==7,max(abs(p-x$p_est))<2e-8)
line("7 scatterplot Pearson p values, maximum difference from rounded output",max(abs(p-x$p_est)))
