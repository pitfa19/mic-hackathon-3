import pickle, io, glob, numpy as np
class Safe(pickle.Unpickler):
    def find_class(self, module, name):
        if module.split('.')[0] == 'numpy': return super().find_class(module, name)
        raise pickle.UnpicklingError(f"blocked {module}.{name}")
def load_all(d='t13/data'):
    out = {}
    for f in sorted(glob.glob(d + '/*.pkl')):
        out[f.split('/')[-1][:-4]] = Safe(open(f, 'rb')).load()
    return out
