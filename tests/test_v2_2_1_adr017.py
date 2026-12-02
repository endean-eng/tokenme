"""
Zero-dependency standard-library unit and integration test suite for tokenme-sync.py (v2.2.1)
verifying ADR-017 non-blocking budget advisories, [#ovrd:xxxxxx] cryptographic overage locks,
TTY/CSPRNG gating, hidden CLI isolation, and ADR-018 [SIG_DRIFT] composition.
"""

from __future__ import annotations

import re
import subprocess
import sys
import unittest
from pathlib import Path
from typing import Callable, Dict, List, Optional, Tuple
from unittest import mock

try:
    from tests.harness import TokenmeTestCase, load_tokenme_sync_module
except ImportError:
    from harness import TokenmeTestCase, load_tokenme_sync_module


ts = load_tokenme_sync_module()
REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPT_PATH = REPO_ROOT / "tokenme-sync.py"


class TokenmeSyncV221ADR017TestSuite(TokenmeTestCase):
    """Verifies ADR-017 budget advisory, [#ovrd:xxxxxx] verification, and --override-budget invariants."""

    ts_mod = ts
    tmp_prefix = "tokenme_test_v221_adr017_"

    @staticmethod
    def _replace_row_role(row_line: str, fn: Callable[[str], str]) -> str:
        cells = [c.strip() for c in row_line[1:-1].split("|")]
        cells[4] = fn(cells[4])
        return "| " + " | ".join(cells[:5]) + " |"

    def _write_stamped_tokenme(self, root: Path, raw_text: str) -> None:
        stamped, _ = ts.stamp_state_root_in_text(raw_text, root / "AGENTS.md")
        (root / "TOKENME.txt").write_text(stamped, encoding="utf-8", newline="\n")

    def _mutate_file_role(
        self, root: Path, rel_path: str, fn: Callable[[str], str]
    ) -> str:
        text = (root / "TOKENME.txt").read_text(encoding="utf-8")
        row = self._find_file_row(text, rel_path)
        updated_row = self._replace_row_role(row, fn)
        self._write_stamped_tokenme(root, text.replace(row, updated_row, 1))
        return updated_row

    def _write_sample_app(self, root: Path, fn_count: int = 6) -> Path:
        lines: List[str] = ["def alpha(x: int) -> int:", "    return x + 1", ""]
        for i in range(1, fn_count + 1):
            lines.append(f"def fn_{i}(val: int) -> int:")
            lines.append(f"    return val + {i}")
            lines.append("")
        app_path = root / "app.py"
        app_path.write_text("\n".join(lines), encoding="utf-8", newline="\n")
        return app_path

    def _rewrite_sections(
        self,
        root: Path,
        purpose_lines: List[str],
        topology_lines: List[str],
        file_role_map: Dict[str, str],
    ) -> None:
        src_lines = (root / "TOKENME.txt").read_text(encoding="utf-8").splitlines()
        out_lines: List[str] = []
        i = 0
        while i < len(src_lines):
            line = src_lines[i]
            stripped = line.strip()
            if stripped == "# === [PURPOSE] ===":
                out_lines.append(line)
                out_lines.extend(purpose_lines)
                out_lines.append("")
                i += 1
                while i < len(src_lines) and not src_lines[i].strip().startswith("# === ["):
                    i += 1
                continue
            if stripped == "# === [TOPOLOGY] ===":
                out_lines.append(line)
                out_lines.extend(topology_lines)
                out_lines.append("")
                i += 1
                while i < len(src_lines) and not src_lines[i].strip().startswith("# === ["):
                    i += 1
                continue
            replaced = False
            for rel_p, new_role in file_role_map.items():
                if stripped.startswith(f"| `{rel_p}` ") and stripped.endswith("|"):
                    out_lines.append(self._replace_row_role(stripped, lambda _, r=new_role: r))
                    replaced = True
                    break
            if not replaced:
                out_lines.append(line)
            i += 1
        self._write_stamped_tokenme(root, "\n".join(out_lines).rstrip() + "\n")

    def _build_overbudget_repo(
        self,
        root: Path,
        purpose_lines: Optional[List[str]] = None,
        topology_lines: Optional[List[str]] = None,
    ) -> Tuple[Path, List[str], List[str], str]:
        app_path = self._write_sample_app(root, fn_count=6)
        rc, _, _ = self._run_cli([str(root), "--init"])
        self.assertEqual(rc, 0)

        long_purpose = purpose_lines or [
            "SYSTEM: " + ("Deterministic epistemic compiler coordinating multi-shard state " * 4).strip(),
            "BOUNDARY: " + ("Repository AST and opaque assets into cryptographically locked shards " * 3).strip(),
            "RUNTIME: Python >= 3.9 Standard Library Only",
        ]
        long_topology = topology_lines or [
            f"app.py::fn_{i} -> TOKENME.txt::[FILES] : " + (f"Pipeline stage {i} " + ("x" * 95))
            for i in range(1, 7)
        ]
        long_role = (
            "Primary domain orchestrator enforcing deterministic execution invariants, "
            "cryptographic state verification, multi-stage AST extraction, and strict "
            "boundary contracts across repository artifacts without external dependencies."
        )
        self._rewrite_sections(
            root,
            purpose_lines=long_purpose,
            topology_lines=long_topology,
            file_role_map={"app.py": long_role, "AGENTS.md": "Imperative agent governance rules."},
        )
        return app_path, long_purpose, long_topology, long_role

    def test_01_zero_inband_pollution_and_non_blocking_check(self) -> None:
        self._build_overbudget_repo(self.tmp_dir)

        rc_sync, _, err_sync = self._run_cli([str(self.tmp_dir), "--sync"])
        self.assertEqual(rc_sync, 0)
        tokenme_text = (self.tmp_dir / "TOKENME.txt").read_text(encoding="utf-8")
        self.assertNotIn("[BUDGET_EXCEEDED", tokenme_text)
        self.assertIn("[WARN: BUDGET_OVERAGE] TOKENME.txt:[PURPOSE]", err_sync)
        self.assertIn("[WARN: BUDGET_OVERAGE] TOKENME.txt:[TOPOLOGY]", err_sync)
        self.assertIn("[WARN: BUDGET_OVERAGE] 'app.py'", err_sync)

        rc_chk, _, err_chk = self._run_cli([str(self.tmp_dir), "--check"])
        self.assertEqual(rc_chk, 0)
        self.assertIn("[WARN: BUDGET_OVERAGE] TOKENME.txt:[PURPOSE]", err_chk)
        self.assertIn("[WARN: BUDGET_OVERAGE] TOKENME.txt:[TOPOLOGY]", err_chk)
        self.assertIn("[WARN: BUDGET_OVERAGE] 'app.py'", err_chk)

        polluted = tokenme_text.replace(
            "# === [PURPOSE] ===",
            "# === [PURPOSE] ===\n# [BUDGET_EXCEEDED: PURPOSE block is 450 B > 360 B ceiling.]",
            1,
        ).replace(
            "# === [TOPOLOGY] ===",
            "# === [TOPOLOGY] ===\n# [BUDGET_EXCEEDED: TOPOLOGY has 6 edges (800 B); ceiling is 8 edges (672 B).]",
            1,
        )
        app_row = self._find_file_row(polluted, "app.py")
        polluted = polluted.replace(
            app_row,
            self._replace_row_role(app_row, lambda role: f"[BUDGET_EXCEEDED: 250B > 150B] {role}"),
            1,
        )
        self._write_stamped_tokenme(self.tmp_dir, polluted)

        rc_legacy_chk, _, err_legacy_chk = self._run_cli([str(self.tmp_dir), "--check"])
        self.assertEqual(rc_legacy_chk, 0)
        self.assertIn("[WARN: LEGACY_BUDGET_TAG]", err_legacy_chk)

        rc_heal, _, _ = self._run_cli([str(self.tmp_dir), "--sync"])
        self.assertEqual(rc_heal, 0)
        healed_text = (self.tmp_dir / "TOKENME.txt").read_text(encoding="utf-8")
        self.assertNotIn("[BUDGET_EXCEEDED", healed_text)

    def test_02_topology_sig_tag_byte_exclusion(self) -> None:
        self._write_sample_app(self.tmp_dir, fn_count=5)
        self.assertEqual(self._run_cli([str(self.tmp_dir), "--init"])[0], 0)

        bare_edges = [
            f"app.py::fn_{i} -> TOKENME.txt::[FILES] : " + ("m" * 85)
            for i in range(1, 6)
        ]
        bare_bytes = ts.utf8_byte_len("\n".join(bare_edges))
        self.assertLessEqual(bare_bytes, 672)
        self.assertGreater(bare_bytes + len(bare_edges) * 14, 672)

        self._rewrite_sections(
            self.tmp_dir,
            purpose_lines=[
                "SYSTEM: Deterministic test repo.",
                "BOUNDARY: Python module -> TOKENME.txt.",
                "RUNTIME: Python >= 3.9",
            ],
            topology_lines=bare_edges,
            file_role_map={
                "app.py": "Compact domain helper module.",
                "AGENTS.md": "Governance rules.",
            },
        )

        rc_sync, _, err_sync = self._run_cli([str(self.tmp_dir), "--sync"])
        self.assertEqual(rc_sync, 0)
        self.assertNotIn("BUDGET_OVERAGE", err_sync)

        tokenme_text = (self.tmp_dir / "TOKENME.txt").read_text(encoding="utf-8")
        rendered_edges = [
            ln.strip()
            for ln in tokenme_text.splitlines()
            if ln.strip().startswith("app.py::fn_")
        ]
        self.assertEqual(len(rendered_edges), 5)
        self.assertGreater(ts.utf8_byte_len("\n".join(rendered_edges)), 672)

        rc_chk, _, err_chk = self._run_cli([str(self.tmp_dir), "--check"])
        self.assertEqual(rc_chk, 0)
        self.assertNotIn("BUDGET_OVERAGE", err_chk)

        rc_tr, out_tr, _ = self._run_cli([str(self.tmp_dir), "--triage"])
        self.assertEqual(rc_tr, 0)
        self.assertNotIn("BUDGET_OVERAGE", out_tr)
        self.assertIn("STATE: CLEAN | ITEMS: 0", out_tr)

    def test_03_triage_clean_with_advisories_state(self) -> None:
        self._build_overbudget_repo(self.tmp_dir)
        self.assertEqual(self._run_cli([str(self.tmp_dir), "--sync"])[0], 0)

        rc_tr, out_tr, _ = self._run_cli([str(self.tmp_dir), "--triage"])
        self.assertEqual(rc_tr, 0)
        self.assertIn("=== TOKENME MAINTENANCE QUEUE (STATE: CLEAN | ADVISORIES: 3) ===", out_tr)
        self.assertIn("TYPE: BUDGET_OVERAGE (ADVISORY)", out_tr)
        self.assertNotIn("--override-budget", out_tr)
        self.assertNotIn("[#ovrd:", out_tr)

        rc_tr_chk, _, _ = self._run_cli([str(self.tmp_dir), "--triage", "--check"])
        self.assertEqual(rc_tr_chk, 0)

    def test_04_anti_forgery_and_mutation_auto_invalidation(self) -> None:
        self._build_overbudget_repo(self.tmp_dir)
        self.assertEqual(self._run_cli([str(self.tmp_dir), "--sync"])[0], 0)

        tokenme_path = self.tmp_dir / "TOKENME.txt"
        text = tokenme_path.read_text(encoding="utf-8")

        forged_lines: List[str] = []
        in_topo = False
        topo_injected = False
        for line in text.splitlines():
            stripped = line.strip()
            if stripped.startswith("RUNTIME:"):
                forged_lines.append(f"{line} [#ovrd:deadbe]")
                continue
            if stripped == "# === [TOPOLOGY] ===":
                in_topo = True
                forged_lines.append(line)
                continue
            if in_topo and stripped == "" and not topo_injected:
                forged_lines.append("# [#ovrd:deadbe]")
                topo_injected = True
                in_topo = False
                forged_lines.append(line)
                continue
            if stripped.startswith("| `app.py` ") and stripped.endswith("|"):
                forged_lines.append(self._replace_row_role(stripped, lambda role: f"{role} [#ovrd:deadbe]"))
                continue
            forged_lines.append(line)
        self._write_stamped_tokenme(self.tmp_dir, "\n".join(forged_lines).rstrip() + "\n")

        rc_chk, _, err_chk = self._run_cli([str(self.tmp_dir), "--check"])
        self.assertEqual(rc_chk, 2)
        self.assertIn("invalid or forged `[#ovrd:deadbe]`", err_chk)

        rc_tr, out_tr, _ = self._run_cli([str(self.tmp_dir), "--triage"])
        self.assertEqual(rc_tr, 0)
        self.assertIn("TYPE: INVALID_OVRD_LOCK", out_tr)
        self.assertIn("STATE: DIRTY", out_tr)
        self.assertEqual(self._run_cli([str(self.tmp_dir), "--triage", "--check"])[0], 2)

        rc_sync, _, err_sync = self._run_cli([str(self.tmp_dir), "--sync"])
        self.assertEqual(rc_sync, 0)
        self.assertIn("[WARN: INVALID_OVRD_STRIPPED] TOKENME.txt:[PURPOSE]", err_sync)
        self.assertIn("[WARN: INVALID_OVRD_STRIPPED] TOKENME.txt:[TOPOLOGY]", err_sync)
        self.assertIn("[WARN: INVALID_OVRD_STRIPPED] 'app.py'", err_sync)
        self.assertIn("[WARN: BUDGET_OVERAGE] 'app.py'", err_sync)
        cleaned_text = tokenme_path.read_text(encoding="utf-8")
        self.assertNotIn("[#ovrd:deadbe]", cleaned_text)

        copied_sig = ts.compute_ovrd_sig("Completely different unrelated prose.")
        self._mutate_file_role(self.tmp_dir, "app.py", lambda role: f"{role} [#ovrd:{copied_sig}]")

        self.assertEqual(self._run_cli([str(self.tmp_dir), "--check"])[0], 2)
        rc_sync2, _, err_sync2 = self._run_cli([str(self.tmp_dir), "--sync"])
        self.assertEqual(rc_sync2, 0)
        self.assertIn(f"[#ovrd:{copied_sig}]", err_sync2)
        self.assertIn("[WARN: INVALID_OVRD_STRIPPED] 'app.py'", err_sync2)
        self.assertIn("[WARN: BUDGET_OVERAGE] 'app.py'", err_sync2)

        with mock.patch.object(ts, "_confirm_interactive_tty_override", return_value=True):
            self.assertEqual(
                self._run_cli([str(self.tmp_dir), "--override-budget", "app.py"])[0], 0
            )
        rc_chk_valid, _, err_chk_valid = self._run_cli([str(self.tmp_dir), "--check"])
        self.assertEqual(rc_chk_valid, 0)
        self.assertNotIn("[WARN: BUDGET_OVERAGE] 'app.py'", err_chk_valid)

        locked_row = self._find_file_row(tokenme_path.read_text(encoding="utf-8"), "app.py")
        m_ov = ts.RE_OVRD_TAG.search(locked_row)
        self.assertIsNotNone(m_ov)
        ov_token = m_ov.group(0)
        self._mutate_file_role(
            self.tmp_dir,
            "app.py",
            lambda role: role.replace(ov_token, f" Additional edited clause.{ov_token}"),
        )

        self.assertEqual(self._run_cli([str(self.tmp_dir), "--check"])[0], 2)
        rc_sync3, _, err_sync3 = self._run_cli([str(self.tmp_dir), "--sync"])
        self.assertEqual(rc_sync3, 0)
        self.assertIn("[WARN: INVALID_OVRD_STRIPPED] 'app.py'", err_sync3)
        self.assertIn("[WARN: BUDGET_OVERAGE] 'app.py'", err_sync3)
        self.assertNotIn(ov_token.strip(), tokenme_path.read_text(encoding="utf-8"))

    def test_05_adr018_sig_drift_and_ack_composition(self) -> None:
        over_topology = [
            "app.py::alpha -> TOKENME.txt::[FILES] : " + ("Core alpha entrypoint " + ("a" * 90)),
        ] + [
            f"app.py::fn_{i} -> TOKENME.txt::[FILES] : " + (f"Pipeline stage {i} " + ("b" * 95))
            for i in range(1, 7)
        ]
        app_path, _, _, _ = self._build_overbudget_repo(
            self.tmp_dir,
            purpose_lines=[
                "SYSTEM: Deterministic ADR-017/018 test repository.",
                "BOUNDARY: Python module -> TOKENME.txt.",
                "RUNTIME: Python >= 3.9",
            ],
            topology_lines=over_topology,
        )
        self.assertEqual(self._run_cli([str(self.tmp_dir), "--sync"])[0], 0)

        with mock.patch.object(ts, "_confirm_interactive_tty_override", return_value=True):
            self.assertEqual(self._run_cli([str(self.tmp_dir), "--override-budget", "app.py"])[0], 0)
            self.assertEqual(self._run_cli([str(self.tmp_dir), "--override-budget", "TOPOLOGY"])[0], 0)

        tokenme_path = self.tmp_dir / "TOKENME.txt"
        locked_text = tokenme_path.read_text(encoding="utf-8")
        app_row = self._find_file_row(locked_text, "app.py")
        m_file_ov = ts.RE_OVRD_TAG.search(app_row)
        self.assertIsNotNone(m_file_ov)
        file_ov_tag = f"[#ovrd:{m_file_ov.group(1)}]"

        topo_ov_lines = [
            ln.strip()
            for ln in locked_text.splitlines()
            if ts.RE_TOPOLOGY_OVRD_LINE.match(ln.strip())
        ]
        self.assertEqual(len(topo_ov_lines), 1)
        topo_ov_line = topo_ov_lines[0]

        alpha_edge_before = next(
            ln.strip()
            for ln in locked_text.splitlines()
            if ln.strip().startswith("app.py::alpha ->")
        )
        m_old_edge_sig = ts.RE_SIG_TAG.search(alpha_edge_before)
        self.assertIsNotNone(m_old_edge_sig)

        rc_chk0, _, err_chk0 = self._run_cli([str(self.tmp_dir), "--check"])
        self.assertEqual(rc_chk0, 0)
        self.assertNotIn("BUDGET_OVERAGE", err_chk0)
        self.assertNotIn("INVALID_OVRD_STRIPPED", err_chk0)

        app_src = app_path.read_text(encoding="utf-8").replace(
            "def alpha(x: int) -> int:\n    return x + 1",
            "def alpha(x: int, scale: int = 2) -> int:\n    return abs(x) * scale",
        )
        app_path.write_text(app_src, encoding="utf-8", newline="\n")

        rc_sync, _, err_sync = self._run_cli([str(self.tmp_dir), "--sync"])
        self.assertEqual(rc_sync, 0)
        self.assertNotIn("INVALID_OVRD_STRIPPED", err_sync)
        self.assertNotIn("BUDGET_OVERAGE", err_sync)

        drifted_text = tokenme_path.read_text(encoding="utf-8")
        drifted_row = self._find_file_row(drifted_text, "app.py")
        self.assertIn("[SIG_DRIFT:", drifted_row)
        self.assertIn(file_ov_tag, drifted_row)
        self.assertIn(topo_ov_line, drifted_text)

        rc_ack, _, err_ack = self._run_cli([str(self.tmp_dir), "--ack", "app.py"])
        self.assertEqual(rc_ack, 0)
        self.assertNotIn("INVALID_OVRD_STRIPPED", err_ack)
        self.assertNotIn("BUDGET_OVERAGE", err_ack)

        acked_text = tokenme_path.read_text(encoding="utf-8")
        acked_row = self._find_file_row(acked_text, "app.py")
        self.assertNotIn("[SIG_DRIFT:", acked_row)
        self.assertIn(file_ov_tag, acked_row)
        self.assertIn(topo_ov_line, acked_text)

        alpha_edge_after = next(
            ln.strip()
            for ln in acked_text.splitlines()
            if ln.strip().startswith("app.py::alpha ->")
        )
        m_new_edge_sig = ts.RE_SIG_TAG.search(alpha_edge_after)
        self.assertIsNotNone(m_new_edge_sig)
        self.assertNotEqual(m_old_edge_sig.group(1), m_new_edge_sig.group(1))

        rc_chk_final, _, err_chk_final = self._run_cli([str(self.tmp_dir), "--check"])
        self.assertEqual(rc_chk_final, 0)
        self.assertNotIn("BUDGET_OVERAGE", err_chk_final)

    def test_06_headless_rejection_and_interactive_stamping(self) -> None:
        self._build_overbudget_repo(self.tmp_dir)
        self.assertEqual(self._run_cli([str(self.tmp_dir), "--sync"])[0], 0)

        proc = subprocess.run(
            [sys.executable, str(SCRIPT_PATH), str(self.tmp_dir), "--override-budget", "app.py"],
            input="ABCD\n",
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(proc.returncode, 2)
        self.assertIn("[OVERRIDE REJECTED]", proc.stderr)
        tokenme_path = self.tmp_dir / "TOKENME.txt"
        self.assertNotIn("[#ovrd:", tokenme_path.read_text(encoding="utf-8"))

        with mock.patch.object(ts, "_confirm_interactive_tty_override", return_value=True):
            self.assertEqual(self._run_cli([str(self.tmp_dir), "--override-budget", "app.py"])[0], 0)
            self.assertEqual(self._run_cli([str(self.tmp_dir), "--override-budget", "PURPOSE"])[0], 0)
            self.assertEqual(self._run_cli([str(self.tmp_dir), "--override-budget", "TOPOLOGY"])[0], 0)

            rc_chk, _, err_chk = self._run_cli([str(self.tmp_dir), "--check"])
            self.assertEqual(rc_chk, 0)
            self.assertNotIn("BUDGET_OVERAGE", err_chk)

            stamped_text = tokenme_path.read_text(encoding="utf-8")
            stamped_lines = [ln.strip() for ln in stamped_text.splitlines()]
            self.assertTrue(
                any(ln.startswith("RUNTIME:") and ts.RE_OVRD_TAG.search(ln) for ln in stamped_lines)
            )
            self.assertTrue(any(ts.RE_TOPOLOGY_OVRD_LINE.match(ln) for ln in stamped_lines))
            self.assertIsNotNone(ts.RE_OVRD_TAG.search(self._find_file_row(stamped_text, "app.py")))

            self.assertEqual(
                self._run_cli([str(self.tmp_dir), "--override-budget", "untracked.py"])[0], 2
            )

            (self.tmp_dir / "unfilled.py").write_text("def stub() -> None:\n    pass\n", encoding="utf-8")
            self.assertEqual(self._run_cli([str(self.tmp_dir), "--sync"])[0], 0)
            self.assertEqual(
                self._run_cli([str(self.tmp_dir), "--override-budget", "unfilled.py"])[0], 2
            )

            cold_dir = self.tmp_dir / "cold_repo"
            cold_dir.mkdir()
            (cold_dir / "mod.py").write_text("def run() -> int:\n    return 1\n", encoding="utf-8")
            self.assertEqual(self._run_cli([str(cold_dir), "--init"])[0], 0)
            self.assertEqual(
                self._run_cli([str(cold_dir), "--override-budget", "PURPOSE"])[0], 2
            )
            self.assertEqual(
                self._run_cli([str(cold_dir), "--override-budget", "TOPOLOGY"])[0], 2
            )

            app_path = self.tmp_dir / "app.py"
            stale_src = re.sub(
                r"def fn_1\(val: int\) -> int:\n    return val \+ 1\n",
                "",
                app_path.read_text(encoding="utf-8"),
            )
            app_path.write_text(stale_src, encoding="utf-8", newline="\n")
            self.assertEqual(
                self._run_cli([str(self.tmp_dir), "--override-budget", "TOPOLOGY"])[0], 2
            )

    def test_07_hidden_flag_and_agents_isolation(self) -> None:
        rc_help, out_help, err_help = self._run_cli(["--help"])
        self.assertEqual(rc_help, 0)
        self.assertNotIn("--override-budget", out_help)
        self.assertNotIn("--override-budget", err_help)

        self.assertNotIn("<!--", ts.DEFAULT_AGENTS_MD_TEMPLATE)
        self.assertNotIn("--override-budget", ts.DEFAULT_AGENTS_MD_TEMPLATE)
        self.assertNotIn("[#ovrd:", ts.DEFAULT_AGENTS_MD_TEMPLATE)
        self.assertNotIn("[BUDGET_EXCEEDED]", ts.DEFAULT_AGENTS_MD_TEMPLATE)

        agents_text = (REPO_ROOT / "AGENTS.md").read_text(encoding="utf-8")
        self.assertNotIn("<!--", agents_text)
        self.assertNotIn("--override-budget", agents_text)
        self.assertNotIn("[#ovrd:", agents_text)


if __name__ == "__main__":
    unittest.main(verbosity=2)
