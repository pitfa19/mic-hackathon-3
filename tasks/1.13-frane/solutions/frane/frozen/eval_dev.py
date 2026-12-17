"""Development evaluation script: runs ONLY on DEV real maps and SIM_DEV simulated maps.
NEVER touches any FINAL locked map!
"""
import os
for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_k, "2")

import json
import time
import pathlib
import numpy as np
from sklearn.metrics import adjusted_rand_score

import data_io
import sim_data
import methods


def eval_map(M, expected_k=None, is_shuffled=False):
    t0 = time.time()
    P = methods.prepare_map(M, smooth=True, slope_correct=False)
    base = methods.run_baselines(P, M=M, k_max=6)
    vpr = methods.run_vpr(P, k_max=6)

    rec = dict(
        name=M["name"],
        kind=M["kind"],
        pass_mode=P["pass_mode"],
        grid=f"{M['ny']}x{M['nx']}",
        expected_k=expected_k,
        is_shuffled=is_shuffled,
        shift=list(P["shift"]),
        align_corr=round(P["align_corr"], 3),
        r_pass_top3=round(P["r_pass_top3"], 3),
        r_spatial_top3=round(P["r_spatial_top3"], 3),
        bad_frac=round(P["diagnostics"]["bad_frac"], 4),
        nc_frac=round(P["diagnostics"]["non_contact_frac"], 4),
        slope_r2_max=round(P["diagnostics"]["slope_r2_max"], 3),
        row_r2_max=round(P["diagnostics"]["row_r2_max"], 3),
        vpr_k=vpr["k"],
        vpr_low=vpr["k_low"],
        vpr_high=vpr["k_high"],
        vpr_status=vpr["status"],
        vpr_cand_k=vpr["cand_k"],
        vpr_reason=vpr["reason"],
        vpr_artifacts=vpr["artifacts"],
        vpr_pass_ari=None if np.isnan(vpr["ver_pass_ari"]) else round(vpr["ver_pass_ari"], 3),
        area_fracs=[round(x, 3) for x in vpr["area_fracs"]],
        k_otsu=base["otsu_adhesion"]["k"],
        k_old4=base["old_k4"]["k"],
        k_sil=base["kmeans_silhouette"]["k"],
        k_bic=base["gmm_bic"]["k"],
        k_gap=base["gap_stat"]["k"],
        k_stab=base["resample_stability"]["k"],
        k_pass=base["pass_agreement"]["k"],
        cand_summary=vpr["cand_summary"],
        wall_s=round(time.time() - t0, 2),
    )

    # Ground-truth ARI & IoU on simulated maps
    if M.get("labels_true") is not None and not is_shuffled:
        lt = M["labels_true"]
        vm = P["full_valid"]
        if M.get("k_true", 1) == 1:
            rec["vpr_ari"] = 1.0 if vpr["k"] == 1 else 0.0
            rec["vpr_iou"] = 1.0 if vpr["k"] == 1 else float((vpr["labels"][vm] == 0).mean())
        else:
            rec["vpr_ari"] = round(float(adjusted_rand_score(lt[vm], vpr["labels"][vm])), 3)
            _, _, miou, miniou = methods.match_labels(lt, vpr["labels"], valid_mask=vm)
            rec["vpr_iou"] = round(miou, 3)
            rec["vpr_min_iou"] = round(miniou, 3)
            rec["otsu_ari"] = round(float(adjusted_rand_score(lt[vm], base["otsu_adhesion"]["labels"][vm])), 3)
            rec["sil_ari"] = round(float(adjusted_rand_score(lt[vm], base["kmeans_silhouette"]["labels"][vm])), 3)
            rec["bic_ari"] = round(float(adjusted_rand_score(lt[vm], base["gmm_bic"]["labels"][vm])), 3)
            rec["old4_ari"] = round(float(adjusted_rand_score(lt[vm], base["old_k4"]["labels"][vm])), 3)
    return rec, P, vpr, base


def main():
    t_all = time.time()
    out_dir = pathlib.Path("out_dev")
    out_dir.mkdir(exist_ok=True)
    if not pathlib.Path("sim_dev").exists():
        sim_data.save_suite("sim_dev", "SIM_DEV", 100)

    results = []

    print("=== SIM_DEV (12 simulated maps) ===")
    hdr = f"{'Map':28s} {'True':>4s} {'VPR':>9s} {'Status':>12s} {'BIC':>3s} {'Gap':>3s} {'Sil':>3s} {'Stb':>3s} {'PAs':>3s} {'ARI':>6s} {'IoU':>6s} {'pARI':>5s} {'rSp':>5s} {'rPs':>5s}"
    print(hdr)
    for sc in sim_data.SCENARIOS:
        M = data_io.load_sim_npz(f"sim_dev/SIM_DEV_{sc}.npz")
        is_shuf = (sc == "k2_shuffled")
        exp = 1 if is_shuf else M["k_true"]
        rec, _, _, _ = eval_map(M, expected_k=exp, is_shuffled=is_shuf)
        results.append(rec)
        rng_s = f"{rec['vpr_k']}[{rec['vpr_low']}-{rec['vpr_high']}]"
        ari_s = f"{rec.get('vpr_ari', float('nan')):6.3f}" if "vpr_ari" in rec else "   -  "
        iou_s = f"{rec.get('vpr_iou', float('nan')):6.3f}" if "vpr_iou" in rec else "   -  "
        pari_s = f"{rec['vpr_pass_ari']:5.2f}" if rec["vpr_pass_ari"] is not None else "  -  "
        print(f"{rec['name']:28s} {str(exp):>4s} {rng_s:>9s} {rec['vpr_status'][:12]:>12s} {rec['k_bic']:3d} {rec['k_gap']:3d} {rec['k_sil']:3d} {rec['k_stab']:3d} {rec['k_pass']:3d} {ari_s} {iou_s} {pari_s} {rec['r_spatial_top3']:5.2f} {rec['r_pass_top3']:5.2f}")

    print("\n=== REAL DEV MAPS (known recipe + Bruker consistency) ===")
    dev_expected = {
        "SBS-PS": 2,
        "FV_FigS5_m01": 2, "FV_FigS5_p01": 2,
        "FV_Fig2_1730": 2, "FV_Fig2_1492": 2,
    }
    print(f"{'Map':16s} {'Exp':>4s} {'VPR':>9s} {'Status':>12s} {'BIC':>3s} {'Gap':>3s} {'Sil':>3s} {'Stb':>3s} {'PAs':>3s} {'pARI':>5s} {'rSp':>5s} {'rPs':>5s} {'nc%':>5s} {'slR2':>5s} {'rwR2':>5s} {'areas'}")
    for mid in data_io.DEV_REAL_IDS:
        assert mid not in data_io.FINAL_REAL_IDS, f"Attempted to read FINAL map {mid}!"
        M = data_io.load_any(mid)
        exp = dev_expected.get(mid, None)
        rec, P, vpr, base = eval_map(M, expected_k=exp)
        results.append(rec)
        rng_s = f"{rec['vpr_k']}[{rec['vpr_low']}-{rec['vpr_high']}]"
        pari_s = f"{rec['vpr_pass_ari']:5.2f}" if rec["vpr_pass_ari"] is not None else "  -  "
        print(f"{rec['name']:16s} {str(exp or '?'):>4s} {rng_s:>9s} {rec['vpr_status'][:12]:>12s} {rec['k_bic']:3d} {rec['k_gap']:3d} {rec['k_sil']:3d} {rec['k_stab']:3d} {rec['k_pass']:3d} {pari_s} {rec['r_spatial_top3']:5.2f} {rec['r_pass_top3']:5.2f} {rec['nc_frac']*100:5.1f} {rec['slope_r2_max']:5.2f} {rec['row_r2_max']:5.2f} {rec['area_fracs']}")

    # Real shuffled control on SBS-PS + smoothing ablation
    print("\n=== SBS-PS CONTROLS (unsmoothed vs smoothed, shuffled control) ===")
    M_sbs = data_io.load_any("SBS-PS")
    P_unsm = methods.prepare_map(M_sbs, smooth=False, slope_correct=False)
    vpr_unsm = methods.run_vpr(P_unsm)
    P_sm = methods.prepare_map(M_sbs, smooth=True, slope_correct=False)
    vpr_sm = methods.run_vpr(P_sm)
    print(f"SBS-PS unsmoothed: k={vpr_unsm['k']}[{vpr_unsm['k_low']}-{vpr_unsm['k_high']}] pass_ARI={vpr_unsm['ver_pass_ari']:.3f}")
    print(f"SBS-PS smoothed  : k={vpr_sm['k']}[{vpr_sm['k_low']}-{vpr_sm['k_high']}] pass_ARI={vpr_sm['ver_pass_ari']:.3f}")

    # Shuffled SBS-PS (same permutation on aligned F and B)
    rng = np.random.default_rng(42)
    ny, nx, n = M_sbs["F_a"].shape
    perm = rng.permutation(ny * nx)
    M_shuf = dict(M_sbs)
    M_shuf["name"] = "SBS-PS_shuffled"
    M_shuf["F_a"] = M_sbs["F_a"].reshape(-1, n)[perm].reshape(ny, nx, n)
    M_shuf["d_a"] = M_sbs["d_a"].reshape(-1, n)[perm].reshape(ny, nx, n)
    M_shuf["topo_a"] = M_sbs["topo_a"].ravel()[perm].reshape(ny, nx)
    # Shift B by (0, 2) first so pixels correspond before permuting
    Fb_al = methods._apply_shift(M_sbs["F_b"], (0, 2))
    db_al = methods._apply_shift(M_sbs["d_b"], (0, 2))
    tb_al = methods._apply_shift(M_sbs["topo_b"], (0, 2))
    M_shuf["F_b"] = Fb_al.reshape(-1, n)[perm].reshape(ny, nx, n)
    M_shuf["d_b"] = db_al.reshape(-1, n)[perm].reshape(ny, nx, n)
    M_shuf["topo_b"] = tb_al.ravel()[perm].reshape(ny, nx)
    rec_shuf, _, _, _ = eval_map(M_shuf, expected_k=1, is_shuffled=True)
    results.append(rec_shuf)
    print(f"SBS-PS shuffled  : k={rec_shuf['vpr_k']}[{rec_shuf['vpr_low']}-{rec_shuf['vpr_high']}] status={rec_shuf['vpr_status']} r_spatial={rec_shuf['r_spatial_top3']:.3f} r_pass={rec_shuf['r_pass_top3']:.3f} k_bic={rec_shuf['k_bic']} k_sil={rec_shuf['k_sil']}")

    with open(out_dir / "dev_results.json", "w") as f:
        json.dump(results, f, indent=2)
    print(f"\nSaved {out_dir / 'dev_results.json'} in {time.time()-t_all:.1f}s")


if __name__ == "__main__":
    main()
