# svart.py dir id,.. : areas that got no light at all (coinciding surfaces), as crops for RUTA
import sys, numpy as np
from scipy.ndimage import label, find_objects, binary_opening, uniform_filter
for i in sys.argv[2].split(','):
    d = np.load(f'{sys.argv[1]}/{i}.npz')['den'].astype(np.float32); l = d.max(-1); m = l < np.median(l) * .012; h, w = l.shape; m = binary_opening(m, np.ones((3, 3))); L, n = label(m, np.ones((3, 3))); o = find_objects(L); r = []
    for k, s in enumerate(o): a = int((L[s] == k + 1).sum()); a >= 14 and r.append((a, s[1].start, s[0].start, s[1].stop, s[0].stop))
    print(i, len(r), 'fläckar', sorted(r, reverse=True)[:14])
