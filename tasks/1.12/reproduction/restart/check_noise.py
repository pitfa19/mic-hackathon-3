"""Count preferences for altered scans relative to their original."""
import sys
from pathlib import Path
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import nhfall
import perturb
import reward
from common import frozen


def main():
    old = frozen()
    counts = Counter()
    files = nhfall.find_scans(*sys.argv[1:])
    if len(files) != 40:
        raise ValueError(f'Expected 40 original scans, found {len(files)}')
    for path in files.values():
        scan = nhfall.load(path)
        attr, ch = scan['attrs'], scan['channels']
        gain = attr['spm_probe_calibration_deflection_sensitivity'] * 1e9
        sp = attr['z_ctrl_setpoint_value']
        f, b = nhfall.topo_nm(scan)
        ef, eb = [(ch[d, 'Z-Controller In'] - sp) * gain for d in ('Forward', 'Backward')]
        before = old(f, b)['score']
        after = reward.score(f, b, ef, eb, detail=False)['score']
        for name, a, z, c, d in perturb.cases(f, b, ef, eb, scan['sha256']):
            counts['n'] += 1
            counts['frozen'] += int(old(a, z)['score'] > before)
            counts['candidate'] += int(reward.score(a, z, c, d, detail=False)['score'] > after)
    print(dict(counts))
    if counts != {'n': 280, 'frozen': 276, 'candidate': 0}:
        raise SystemExit('Sensitivity counts changed')


if __name__ == '__main__':
    main()
