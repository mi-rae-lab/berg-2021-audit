"""Revisit the two aggregate feasibility examples with SciPy and explicit Wald tests."""
import sys
import numpy as np
from scipy.linalg import eigvalsh
from scipy.stats import f,t
from scipy.optimize import least_squares
import models as cert

if not __debug__:
    raise RuntimeError("Assertions are required.")

M = np.array(list(map(float,cert.M)))
C = np.array(list(map(float,cert.C)))
A = np.sqrt(4*M-C)
# The published raw means serve only as starting shapes for transformed responses.
raw = np.array([[32.,60,65,74],[2.7,5,6.1,6.9],[36,73,79,87],[2.1,5.2,6.2,7.5],
                [7,27,28,37],[.6,2.7,2.9,3.4],[23,37,43,47]])
target_p = np.array([[0,0,0],[.027,0,0],[0,0,0],[.001,0,0],[.03,.018,0],
                     [.02,.006,0],[1,1,.04]])
idx = np.triu_indices(4,1)
init = (raw-raw[:,0:1])/(raw[:,3:4]-raw[:,0:1])
targets = t.isf((1-(1-np.minimum(np.where(target_p==0,.00090,target_p),.99))**
                 (1/np.array([4,5,6])))/2,35)
quiet_t = t.isf((1-(1-.014)**(1/3))/2,35)

def center(x):
    return x-np.mean(x,axis=-1,keepdims=True)

def differences(x):
    return x[...,idx[1]]-x[...,idx[0]]

def shape(w):
    b = center(np.r_[0.,w[:3]])
    x = center(np.hstack((np.zeros((7,1)),np.vstack([w[3:].reshape(6,2),init[6,1:3]]),
                         np.ones((7,1)))))
    x = x*A[:,None]/np.linalg.norm(x,axis=1,keepdims=True)
    return b,x

def penalty(w,second):
    b,x = shape(w)
    y = x+np.sqrt(C)[:,None]*b
    tt = differences(y)/np.sqrt(2+differences(b)**2)
    H = y@(np.eye(4)-np.outer(b,b)/(1+b@b))@y.T
    r = tt[:,:3]-targets
    r[target_p==0] = np.minimum(0,r[target_p==0])
    r[target_p==1] = np.maximum(0,abs(tt[:,:3][target_p==1])-2.68)
    r2 = np.maximum(0,np.abs(tt[:,3:])-2.45)
    r2[3,1] = tt[3,4]-quiet_t
    gate = [max(0,H[-1,-1]-8.55)] if second else []
    return np.r_[r.ravel(),r2.ravel(),np.minimum(0,np.diff(x,axis=1)-.01).ravel(),
                 gate,.0001*(w[3:]-init[:6,1:3].ravel()),
                 np.minimum(0,tt[:,2]-tt[:,1]),np.minimum(0,tt[:,1]-tt[:,0])]

def search(tag):
    # Diagnostic optimizer only. The independent interval checks use fixed inputs.
    result = least_squares(penalty,np.r_[.28,.33,.36,init[:6,1:3].ravel()],
                           args=(tag=="II",),gtol=1e-13)
    b,x = shape(result.x)
    y = x+np.sqrt(C)[:,None]*b
    H = y@(np.eye(4)-np.outer(b,b)/(1+b@b))@y.T
    candidates = []
    for rho in np.arange(100,900)/1000:
        E = 35*((1-rho)*np.eye(7)+rho)
        lam = np.linalg.det(E)/np.linalg.det(H+E)
        rao = np.sqrt(437/53)
        den = rao*32.5-9.5
        stat = (lam**(-1/rao)-1)*den/21
        if 2.775 < stat < 2.785 and .0005 < f.sf(stat,21,den) < .0015:
            candidates.append(float(rho))
    print(tag,"cost",result.cost,"suggested coordinates",result.x.round(8).tolist(),
          "candidate residual correlations",candidates)

def crosscheck(tag):
    rho,contrasts,shapes = cert.CERT[tag]
    b,x = shape(np.fromstring(contrasts+" "+shapes,sep=" "))
    mv,uni,pairs,_,_ = cert.construct(tag,rho,contrasts,shapes)
    # Five fitted-space coordinates, no participant observations.
    D = np.eye(5)
    D[:4,4] = b
    fit = np.vstack([x.T,-np.sqrt(C)])
    coef = np.linalg.solve(D,fit)
    covariance = np.linalg.inv(D.T@D)
    T = np.eye(5)[idx[1]]-np.eye(5)[idx[0]]
    def ss(L):
        return (L@coef).T@np.linalg.solve(L@covariance@L.T,L@coef)
    H = ss(T[:3])
    np.testing.assert_allclose(np.diag(ss(np.vstack([T[:3],np.eye(5)[4]]))),4*M)
    np.testing.assert_allclose(np.diag(ss(np.eye(5)[4:])),C)
    E = 35*((1-float(rho))*np.eye(7)+float(rho))
    roots = eigvalsh(H,E)
    lam = np.prod(1/(1+roots))
    np.testing.assert_allclose(lam,float(mv[3]),rtol=1e-12)
    np.testing.assert_allclose(f.sf(np.diag(H)/3,3,35),[float(row[9]) for row in uni],rtol=1e-11)
    test = (T@coef)/np.sqrt(np.diag(T@covariance@T.T))[:,None]
    probs = np.sort(2*t.sf(abs(test),35),axis=0)
    adj = np.maximum.accumulate(-np.expm1(np.log1p(-probs)*np.arange(6,0,-1)[:,None]),axis=0)
    np.testing.assert_allclose(adj.T.ravel(),[float(row[7]) for row in pairs],rtol=1e-11)
    print(tag,"Wald tests, generalized eigenvalues, 7 channel and 42 adjusted tails agree.")

if __name__ == "__main__":
    if sys.argv[1:] not in ([],["--search"]):
        raise SystemExit("usage: python scripts/model_search.py [--search]")
    for tag in cert.CERT:
        if "--search" in sys.argv:
            search(tag)
        crosscheck(tag)

