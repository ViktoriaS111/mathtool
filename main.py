from calc.sorting import *
import time
from calc.arrays import fill

f = fill(2000)

def timee(meth):
    b = f.copy()
    t1 = time.perf_counter()
    meth(b)
    t2 = time.perf_counter() - t1
    print(f'{meth}', t2)

timee(bubble)
timee(selection)
timee(insertion)
timee(counting)
timee(quick)
timee(merge)
timee(heap)