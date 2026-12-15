"""So sánh có cặp (McNemar) giữa mốc trước ST2 (M5) và bản hiện tại sau ST2.

Cách chạy từ thư mục gốc repo:
    python -m stretch.compare_st2 --pre-sha dffc50f
    python -m stretch.compare_st2 --pre-sha dffc50f --out results/st2_compare.json
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

LAB = Path(__file__).resolve().parents[1]
if str(LAB) not in sys.path:
    sys.path.insert(0, str(LAB))

from starter.compare import compare_runs  # noqa: E402

DEFAULT_PRE_SHA = "dffc50fbc569dcfe058b20f46fa1059f5244a64a"


def git_show_json(sha: str, rel_path: str) -> dict:
    proc = subprocess.run(
        ["git", "show", f"{sha}:{rel_path}"],
        cwd=LAB,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    return json.loads(proc.stdout)


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def run_compare(pre_sha: str) -> dict:
    pre_chain = git_show_json(pre_sha, "results/cp2_chain.json")
    pre_attr = git_show_json(pre_sha, "results/cp3_attribution.json")

    cur_chain = load_json(LAB / "results" / "cp2_chain.json")
    cur_attr = load_json(LAB / "results" / "cp3_attribution.json")
    frozen_sha = (LAB / "data" / "my_slice" / "manifest.sha256").read_text(encoding="utf-8").strip()

    pre_after = pre_chain["after"]
    cur_after = cur_chain["after"]

    pre_ids = sorted(pre_after["case_pass_hat_k"].keys())
    cur_ids = sorted(cur_after["case_pass_hat_k"].keys())
    if pre_ids != cur_ids:
        raise ValueError(f"Danh sách case_id không khớp: {len(pre_ids)} vs {len(cur_ids)}")
    if pre_after["k"] != cur_after["k"]:
        raise ValueError(f"Số seed k không khớp: {pre_after['k']} vs {cur_after['k']}")

    cmp_out = compare_runs(
        pre_after,
        cur_after,
        pre_chain["manifest_sha256"],
        cur_chain["manifest_sha256"],
        frozen_sha,
    )

    decide_before = pre_attr["after"]["table"].get("DECIDE", 0)
    decide_after = cur_attr["after"]["table"].get("DECIDE", 0)
    discordant = cmp_out["paired"]["fixed"] + cmp_out["paired"]["broken"]
    note = (
        "Không có cặp lệch (fixed + broken = 0), p = 1.0 — không suy diễn cải thiện thống kê."
        if discordant == 0
        else (
            f"Có {discordant} cặp lệch (fixed={cmp_out['paired']['fixed']}, broken={cmp_out['paired']['broken']}), "
            f"McNemar p = {cmp_out['mcnemar_p']:.6f}."
        )
    )

    return {
        "pre_st2_sha": pre_sha,
        "manifest_sha256": cur_chain["manifest_sha256"],
        "same_manifest": cmp_out["same_manifest"],
        "n_cases": len(cur_ids),
        "k": cur_after["k"],
        "pass_hat_k_before": pre_after["pass_hat_k"],
        "pass_hat_k_after": cur_after["pass_hat_k"],
        "delta_pass_hat_k": cmp_out["delta_pass_hat_k"],
        "decide_before": decide_before,
        "decide_after": decide_after,
        "cost_per_solved_vnd_before": pre_after["cost_per_solved_vnd"],
        "cost_per_solved_vnd_after": cur_after["cost_per_solved_vnd"],
        "delta_cost_per_solved_vnd": cmp_out["delta_cost_per_solved_vnd"],
        "paired": cmp_out["paired"],
        "mcnemar_p": cmp_out["mcnemar_p"],
        "regressed_cases": cmp_out["regressed_cases"],
        "note": note,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--pre-sha", default=DEFAULT_PRE_SHA, help="Commit SHA của mốc evidence/pre-st2")
    ap.add_argument("--out", default="", help="Đường dẫn file JSON đầu ra (tuỳ chọn)")
    args = ap.parse_args(argv)

    result = run_compare(args.pre_sha)
    text = json.dumps(result, ensure_ascii=False, indent=2)
    print(text)
    if args.out:
        out_path = Path(args.out)
        if not out_path.is_absolute():
            out_path = LAB / out_path
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(text + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
