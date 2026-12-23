# New binary64 demonstrator, not the original arbitrary-precision timing harness.
import math
def _seed(x):
    if not isinstance(x,(float,int)) or isinstance(x,bool) or not math.isfinite(x) or not 0<x<2*math.pi:
        raise ValueError('seed must be finite and strictly between 0 and 2*pi')
    return float(x)
def correct_atan(x):
    x=_seed(x)
    denom=1-math.cos(x)
    if denom==0:raise ValueError('seed too close to a singular endpoint for this binary64 demonstrator')
    return x+2*math.atan(math.sin(x)/denom)
def correct_series(x, terms=3):
    x=_seed(x)
    if type(terms) is not int or not 1<=terms<=10000:raise ValueError('terms must be 1..10000')
    denom=1-math.cos(x)
    if denom==0:raise ValueError('seed too close to a singular endpoint for this binary64 demonstrator')
    u=math.sin(x)/denom
    if abs(u)>1:raise ValueError('power series requires abs(cot(x/2)) <= 1')
    correction=math.fsum((-1)**k*u**(2*k+1)/(2*k+1) for k in range(terms))
    # Bound is analytic truncation only, not binary64 rounding.
    return x+2*correction, 2*abs(u)**(2*terms+1)/(2*terms+1)
if __name__=='__main__':
    for seed in [2.8,3.0,3.2,3.5]:
        value,bound=correct_series(seed,3)
        print(f'seed={seed} corrected={value:.16g} abs_error={abs(value-math.pi):.3g} truncation_bound={bound:.3g}')
