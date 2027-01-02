# delkarta.py <moduldir> <ut.npz> : planes and vertices of a model version, for reusing light that is already baked
import sys, os; sys.path.insert(0, os.path.abspath(sys.argv[1]))
import numpy as np, prep
assert os.path.dirname(os.path.abspath(prep.__file__)) == os.path.abspath(sys.argv[1]), prep.__file__
prep.model(); c, v, H = prep.split(); f = lambda q: np.array([*q['n'], *q['e1'], q['a0'], q['a1'], q['b0'], q['b1'], q['d'], q['pw'], q['ph'], q['x'], q['y']], float)
np.savez(sys.argv[2], H=H, C=np.array([f(q) for q in c]), CM=np.array([q['l'] + '|' + q['m'] for q in c]), P=np.concatenate([q['V'] for q in v]), N=np.concatenate([q['N'] for q in v]), VM=np.concatenate([np.full(len(q['V']), q['l'] + '|' + q['m']) for q in v]))
print(len(c), H, sum(len(q['V']) for q in v))
