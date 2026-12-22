"""Verify all recorded experimental archives offline without rewriting evidence."""
from pathlib import Path
import hashlib
import subprocess
import sys

ROOT = Path(__file__).resolve().parent


STAGES = [
    ("Retention certifier and 970-query replication (Sections 4-6, App. G-H, N)",
     ("round3/verify_archive.py",)),
    ("Browser demonstrator integer-score oracle (App. I)",
     ("application_study/check_archive.py",)),
    ("Historical candidate pools on ArguAna/SciDocs (App. I)",
     ("pool_study/check_archive.py",)),
    ("Historical full-query exact pools on ArguAna/SciDocs (App. I)",
     ("exact_pool_study/check_archive.py",)),
    ("WANDS offline union development (Section 7, App. N.5)",
     ("-m", "lazy_cert_study.verify_archive",
      "lazy_cert_study/results/development-v4.jsonl.gz", "--phase", "development")),
    ("WANDS offline union confirmation and sessions (Section 7, App. J)",
     ("-m", "lazy_cert_study.verify_archive",
      "lazy_cert_study/results/confirmation.jsonl.gz", "--phase", "confirmation")),
    ("Whole-pipeline runtime, MILP control, and backend bridge (App. A.1, E, K, L)",
     ("-m", "reviewer_audit_2026_10_31.check_archive",)),
    ("Decision-level audit, resource profiles, and Mitton pilot (Section 6.3, App. A.2, D.1)",
     ("-m", "decision_audit_2026_10_31.check_archive",)),
    ("Bounded native NLP score-segment pilot (App. L.1)",
     ("-m", "utk_adapter_study.check_archive",)),
    ("Graph refinement, multiword correction panels, and neural cascade (Section 8, App. B, D.2, F)",
     ("-m", "argon_followup_2026_11_01.check_archive",)),
    ("All-query refinement replay and correlated-choice fixture (Section 6.3, App. C, N.2, N.4)",
     ("-m", "claims_consolidation_2026_11_01.check_archive",)),
    ("Full finite-domain UTK adapters RSA-FD / JAA-FD (Section 7.2, App. M)",
     ("-m", "utk_full_domain_2026_11_01.check_archive",)),
    ("Component/budget sensitivity panel and tiny-domain soundness audit (App. O, P)",
     ("-m", "codex_followup_2026_11_05.verify",)),
    ("Complete-cohort graph replay, linear-support probe, and qrel strata (Section 6.4, App. Q)",
     ("-m", "self_review_2026_11_05.verify",)),
]

# These inventories use repository-root-relative paths.
AUDIT_MANIFESTS = [
    "lazy_cert_study/checksums.sha256",
    "reviewer_audit_2026_10_31/checksums.sha256",
    "decision_audit_2026_10_31/checksums.sha256",
    "utk_adapter_study/checksums.sha256",
    "argon_followup_2026_11_01/checksums.sha256",
    "claims_consolidation_2026_11_01/checksums.sha256",
    "utk_full_domain_2026_11_01/checksums.sha256",
]


def verify_manifest(name):
    count = 0
    for line in (ROOT / name).read_text(encoding="utf-8").splitlines():
        expected, relative = line.split("  ", 1)
        actual = hashlib.sha256((ROOT / relative).read_bytes()).hexdigest()
        if actual != expected:
            raise RuntimeError(f"Checksum mismatch in {name}: {relative}")
        count += 1
    print(f"Verified {name}: {count} files", flush=True)


def main():
    if not __debug__:
        raise RuntimeError("Verification requires assertions; disable Python optimization.")
    verify_manifest("integration_checksums.sha256")
    for name in AUDIT_MANIFESTS:
        verify_manifest(name)
    for index, (label, arguments) in enumerate(STAGES, 1):
        print(f"[{index}/{len(STAGES)}] Checking {label}", flush=True)
        subprocess.run([sys.executable, *arguments], cwd=ROOT, check=True)
    print(f"PASS: all {len(STAGES)} recorded archive stages verified. "
          "No raw-data download or new benchmark run was performed.", flush=True)


if __name__ == "__main__":
    main()
