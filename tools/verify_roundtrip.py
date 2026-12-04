#!/usr/bin/env python3
"""Verify 100% token-for-token (float-equivalent) parity between built and baseline .txt files."""

from __future__ import annotations

import argparse
import math
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
# Compiler usage counters are not gameplay data and legitimately differ on recompile.
SKIP_FILES = {"variable_uses.txt", "tag_uses.txt"}


def tokens_equal(a: str, b: str, float_tol: float = 1e-5) -> bool:
    if a == b:
        return True
    try:
        fa = float(a)
        fb = float(b)
    except ValueError:
        return False
    if math.isnan(fa) or math.isnan(fb) or math.isinf(fa) or math.isinf(fb):
        return False
    return abs(fa - fb) <= float_tol


def compare_token_lists(
    base_tokens: list[str],
    built_tokens: list[str],
    float_tol: float = 1e-5,
) -> tuple[bool, str]:
    if len(base_tokens) != len(built_tokens):
        return False, f"token count mismatch: baseline={len(base_tokens)} built={len(built_tokens)}"
    for idx, (bt, ct) in enumerate(zip(base_tokens, built_tokens)):
        if not tokens_equal(bt, ct, float_tol):
            lo = max(0, idx - 3)
            hi = min(len(base_tokens), idx + 4)
            return (
                False,
                f"token #{idx} differs: baseline={bt!r} built={ct!r}\n"
                f"  baseline ctx: {base_tokens[lo:hi]}\n"
                f"  built    ctx: {built_tokens[lo:hi]}",
            )
    return True, f"ok ({len(base_tokens)} tokens)"


def run_self_tests() -> None:
    assert tokens_equal("42", "42")
    assert tokens_equal("-0.781907", "-0.781908", 1e-5)
    assert not tokens_equal("-0.781907", "-0.785398", 1e-5)
    assert not tokens_equal("str_a", "str_b")

    ok, _ = compare_token_lists(["a", "1.000001", "b"], ["a", "1.000002", "b"])
    assert ok
    ok, msg = compare_token_lists(["a", "1"], ["a", "1", "2"])
    assert not ok and "token count mismatch" in msg
    ok, msg = compare_token_lists(["a", "10", "b"], ["a", "11", "b"])
    assert not ok and "token #1 differs" in msg
    assert "variable_uses.txt" in SKIP_FILES


def verify_dirs(baseline_dir: Path, built_dir: Path, float_tol: float = 1e-5) -> int:
    # Compare every .txt generated in built_dir (excluding compiler counters) against baseline_dir.
    candidates = sorted(p.name for p in built_dir.glob("*.txt") if p.name not in SKIP_FILES)
    if not candidates:
        print(f"Error: no .txt files found in {built_dir}", file=sys.stderr)
        return 1

    failures = 0
    for name in candidates:
        base_file = baseline_dir / name
        built_file = built_dir / name
        if not base_file.is_file():
            print(f"FAIL {name}: missing in baseline {baseline_dir}")
            failures += 1
            continue
        base_tokens = base_file.read_text(encoding="utf-8", errors="replace").split()
        built_tokens = built_file.read_text(encoding="utf-8", errors="replace").split()
        ok, detail = compare_token_lists(base_tokens, built_tokens, float_tol)
        status = "PASS" if ok else "FAIL"
        print(f"{status} {name:<26} {detail}")
        if not ok:
            failures += 1

    passed = len(candidates) - failures
    print(f"\nSummary: {passed}/{len(candidates)} files matched 100% (skipped: {sorted(SKIP_FILES)})")
    return 0 if failures == 0 else 1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify round-trip parity between built and baseline Warband .txt files.")
    parser.add_argument("--baseline", type=Path, default=REPO_ROOT / "module", help="Baseline module dir (default: module/)")
    parser.add_argument("--built", type=Path, default=REPO_ROOT / "build", help="Built staging dir (default: build/)")
    parser.add_argument("--tol", type=float, default=1e-5, help="Float tolerance (default: 1e-5)")
    parser.add_argument("--self-test", action="store_true", help="Run internal unit self-checks and exit")
    args = parser.parse_args(argv)

    run_self_tests()
    if args.self_test:
        print("Self-tests passed.")
        return 0

    return verify_dirs(args.baseline.resolve(), args.built.resolve(), args.tol)


if __name__ == "__main__":
    raise SystemExit(main())
