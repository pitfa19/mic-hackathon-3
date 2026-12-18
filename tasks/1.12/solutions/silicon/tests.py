"""One deterministic synthetic fixture for a selected score."""
import json
import sys
import numpy as np
from scipy.ndimage import gaussian_filter
from quality import methods


def test(method):
    rng = np.random.default_rng(822)
    z = gaussian_filter(rng.normal(size=(500,500)), 2)
    a = z + rng.normal(0,.04,z.shape)
    b = z + rng.normal(0,.04,z.shape)
    rows = rng.normal(0,.12,(500,1))
    score = methods[method]
    q = score(a,b)["score"]
    assert 0 < q <= 1
    assert abs(q-score(b,a)["score"]) < 1e-10
    assert abs(q-score(a+27,b-13)["score"]) < 1e-10
    blank = np.zeros_like(z)
    assert score(blank,blank)["score"] == 0
    for invalid in [np.full_like(z,np.nan),a[:-1]]:
        try:
            score(a,invalid)
        except ValueError:
            continue
        raise AssertionError("invalid input accepted")
    line = score(a+rows,b+rows)
    assert "row_steps" in line["flags"] and line["score"] < q
    a1,b1 = (gaussian_filter(x,1.5) for x in [a,b])
    blurred = score(a1,b1)["score"]
    assert blurred < q
    # Adversarial checks are reported even if they invert the order.
    noisy_blur = score(a1+rng.normal(0,.015,z.shape),b1+rng.normal(0,.015,z.shape))["score"]
    shared = gaussian_filter(rng.normal(size=z.shape),1)*.6
    artifact = score(a+shared,b+shared)["score"]
    print(json.dumps(dict(method=method,native=q,shared_rows=line["score"],blurred=blurred,
                          noisy_blur=noisy_blur,shared_texture_artifact=artifact)))


if __name__=="__main__":
    test(sys.argv[1])
