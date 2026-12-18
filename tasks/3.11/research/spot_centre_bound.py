"""Bracket the ambiguity contribution to expected spot-centre error.

One quarter of synthetic groups contain two arcs with nine spots apiece.
Both arcs have the same sampling law. The observation loses their order.
Assume independent uniform angles, independent uniform radii in [5,72]
mrad and no seed or label information. Even knowing both centres, their
labels are equally likely, so by the triangle inequality the best conditional
mean distance is half the separation. Thus E[separation]/8 is a lower
bound on population error. It excludes any extra estimation error.

For larger radius M and smaller m, q=m/M is below one almost surely.
The normalized separation is |1-q exp(i theta)|. Expand the two conjugate
square roots and average their product over the angle. Only equal powers
survive. All surviving terms are nonnegative, so integrate termwise with
joint density 2/(72-5)^2 on 5 <= m <= M <= 72. Bound the omitted tail
and the logarithm with rational intervals before rounding outwards.

This calculation reads no benchmark observations and runs no scorer.
Run with Python 3 from any directory.
"""
from fractions import Fraction as F
import json

nmax=256
a,b=5,72
def log_interval(r,terms=26):
    # log r = 2 atanh(z), bound the positive remaining series geometrically.
    z=(r-1)/(r+1)
    assert 0<z<1
    lower=2*sum(z**(2*i+1)/(2*i+1) for i in range(terms))
    return lower,lower+2*z**(2*terms+1)/((2*terms+1)*(1-z*z))
lo2,hi2=log_interval(F(2))
lo10,hi10=log_interval(F(10,9))
lo,hi=4*lo2-hi10,4*hi2-lo10
assert 0<hi-lo<F(1,10**24)
# M,m sorted iid radii. Fourier angular mean of separation/M
# is the sum of c_n^2*(m/M)^(2n), c_n = binom(1/2,n).
# Integrate the m coordinate first in each nonnegative term.
K=F(2*(b**3-a**3),3*(b-a)**2)
def moment(n,log):
    if n==0:return a+F(2*(b-a),3)
    p=2*n-2
    correction=log if n==1 else (1-F(a,b)**p)/p
    return (K-F(2*a**3,(b-a)**2)*correction)/(2*n+1)
def partial(log,nmax):
    total=moment(0,log)
    c=F(1)
    for n in range(1,nmax+1):
        c*=F(3-2*n,2*n)
        assert c*c<=F(1,4*n**3)
        total+=c*c*moment(n,log)
    return total/8
# For n>=1, (n-1/2)^2(n+1)<=n^3, giving c_n^2<=1/(4n^3)
# by induction. Moment <= K/(2n+1). Tail <= K/64 integral_N^infty x^-4 dx.
lower=partial(hi,nmax)
upper=partial(lo,nmax)+K/(192*nmax**3)
scale=10**9
low=lower*scale//1
high=-((-upper*scale)//1)
assert high-low<25 and low/scale>6.784
assert abs(float(partial(hi,1))-6.784004092445935)<1e-12
if __name__ == '__main__':
    print(json.dumps(dict(through_term=nmax,lower_mrad=low/scale,upper_mrad=high/scale,previous_two_terms_mrad=float(partial(hi,1)),meaning='Enclosure of ambiguity contribution to expected error if both true centres are given without labels. Only the lower endpoint bounds an actual method from below. No finite-panel or zone-axis guarantee.'),indent=2))
