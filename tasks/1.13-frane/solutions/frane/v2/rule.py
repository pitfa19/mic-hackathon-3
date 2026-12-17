"""Version 2 rule "not sure, 1-2" (post-hoc: thresholds set after seeing the locked map FV_Fig1_dPS).

Applies to a saved result record of the frozen code; changes only records whose verdict is 1.
Rule (REVIEW.md): verdict 1 and the k=2 candidate has pass-ARI >= 0.55, Dice >= 0.70, neighbour agreement >= 0.60,
d >= 1.8, and slope and row-drift R^2 both < 0.3  ->  report "not sure, 1-2".
"""
THRESH = dict(pass_ari=0.55, min_dice=0.70, min_nb_rel=0.60, min_d=1.8, max_r2=0.3)

def candidate_fields(rec):
    c = [x for x in rec.get('cand_summary', []) if x['k'] == 2]
    return c[0] if c else None

def fires(rec):
    if rec['vpr_k'] != 1:
        return False
    c = candidate_fields(rec)
    if c is None or c.get('pass_ari') is None:
        return False
    t = THRESH
    return bool(c['pass_ari'] >= t['pass_ari'] and c['min_dice'] >= t['min_dice'] and c['min_nb_rel'] >= t['min_nb_rel']
                and c['min_d'] >= t['min_d'] and rec['slope_r2_max'] < t['max_r2'] and rec['row_r2_max'] < t['max_r2'])

def apply(rec):
    """Return (k, low, high, status) after version 2."""
    k, lo, hi, st = rec['vpr_k'], rec['vpr_low'], rec['vpr_high'], rec['vpr_status']
    if fires(rec):
        return k, lo, max(hi, 2), 'not_sure'
    return k, lo, hi, st

def outcome(truth, k, lo, hi, st):
    """right | unsure_in_range | unsure_out_of_range | confident_wrong. Spatially-incoherent counts as a committed answer."""
    if st == 'not_sure':
        return 'unsure_in_range' if lo <= truth <= hi else 'unsure_out_of_range'
    return 'right' if k == truth else 'confident_wrong'
