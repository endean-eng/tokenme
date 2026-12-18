from __future__ import annotations

import contextlib
import io
import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path
from typing import List
from unittest import mock

try:
    from tests.harness import TokenmeTestCase, load_tokenme_sync_module
except ImportError:
    from harness import TokenmeTestCase, load_tokenme_sync_module


ts = load_tokenme_sync_module()
REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPT_PATH = REPO_ROOT / "tokenme-sync.py"


class TokenmeSyncV310ADR023WhySidecarsTestSuite(TokenmeTestCase):
    ts_mod = ts
    tmp_prefix = "tokenme_test_v310_adr023_"

    def _extract_state_root(self, tokenme_text: str) -> str:
        m = ts.STATE_ROOT_PATTERN.search(tokenme_text)
        self.assertIsNotNone(m)
        assert m is not None
        return m.group(2)

    def _replace_row_role(self, tokenme_path: Path, rel_path: str, new_role: str) -> None:
        text = tokenme_path.read_text(encoding="utf-8")
        row = self._find_file_row(text, rel_path)
        cells = [c.strip() for c in row[1:-1].split("|")]
        cells[4] = new_role
        updated = "| " + " | ".join(cells[:5]) + " |"
        tokenme_path.write_bytes(text.replace(row, updated, 1).encode("utf-8"))

    def _write_flat_pdf(self, path: Path, pages: int = 6, tag: bytes = b"body") -> Path:
        path.parent.mkdir(parents=True, exist_ok=True)
        payload = b"%PDF-1.4\n" + (b"/Type /Page\n" * pages) + b"% " + tag + b"\n%%EOF\n"
        path.write_bytes(payload)
        return path

    def test_01_opt_in_discovery_compound_suffix_badge_and_ovrd_budget_insulation(self) -> None:
        self.assertEqual(ts.VERSION, "3.1.0")
        self.assertEqual(ts.SPEC_VERSION, "3.0")

        repo = self.tmp_dir / "t1_repo"
        repo.mkdir()
        cfg_obj = {
            "config_version": 2,
            "archetypes": {"extension_map": {".txt": "SPEC_DOC"}},
        }
        self._write_config(repo, json.dumps(cfg_obj).encode("utf-8"))
        (repo / "app.py").write_bytes(b"def main() -> int:\n    return 0\n")
        (repo / "notes.txt").write_bytes(b"General design notes.\n")
        (repo / "requirements.txt").write_bytes(b"pytest==8.0.0\n")
        (repo / "prices.csv").write_bytes(
            b"sku,name,price\nSKU-410,Solenoid Valve,\nSKU-411,Check Valve,19.50\n"
        )

        loaded = ts.load_repo_config(repo)
        self.assertEqual(ts.classify_archetype("prices.csv.why.txt", cfg=loaded), "GOVERNANCE")
        self.assertEqual(ts.classify_archetype("notes.txt", cfg=loaded), "SPEC_DOC")

        rc_init, _, err_init = self._run_cli([str(repo), "--init"])
        self.assertEqual(rc_init, 0, msg=err_init)
        self.assertEqual(list(repo.rglob("*.why.txt")), [])

        self._hydrate_all_shards(
            repo,
            topology_edge="app.py::main -> TOKENME.txt::[FILES] : Entrypoint",
        )
        rc_sync0, _, err_sync0 = self._run_cli([str(repo), "--sync"])
        self.assertEqual(rc_sync0, 0, msg=err_sync0)
        self.assertEqual(list(repo.rglob("*.why.txt")), [])

        tok_path = repo / "TOKENME.txt"
        tok_txt0 = tok_path.read_text(encoding="utf-8")
        prices_row0 = self._find_file_row(tok_txt0, "prices.csv")
        m_b = ts.RE_COL2_BUDGET_BYTES.search(prices_row0)
        self.assertIsNotNone(m_b)
        assert m_b is not None
        b_hard = int(m_b.group(1))
        exact_role = "R" * b_hard
        self._replace_row_role(tok_path, "prices.csv", exact_role)

        why_path = repo / "prices.csv.why.txt"
        why_path.write_bytes(
            (
                "# TOKENME WHY SIDECAR | TARGET: prices.csv\n"
                "| Anchor | Class | Constraint & Causal Rationale | Authority / Clear_Condition |\n"
                "| :--- | :--- | :--- | :--- |\n"
                "| `@SKU-410` | `INVARIANT` | Unit list price intentionally blank pending quote. | Engineering Review |\n"
            ).encode("utf-8")
        )

        rc_sync1, _, err_sync1 = self._run_cli([str(repo), "--sync"])
        self.assertEqual(rc_sync1, 0, msg=err_sync1)
        self.assertNotIn("[WARN: BUDGET_OVERAGE] 'prices.csv'", err_sync1)

        stamped_why = why_path.read_text(encoding="utf-8")
        self.assertRegex(stamped_why, r"`@SKU-410` `\[#sig:[0-9a-f]{6}\]`")

        tok_txt1 = tok_path.read_text(encoding="utf-8")
        self.assertNotEqual(self._find_file_row(tok_txt1, "notes.txt", required=False), "")
        self.assertNotEqual(self._find_file_row(tok_txt1, "requirements.txt", required=False), "")
        self.assertEqual(self._find_file_row(tok_txt1, "prices.csv.why.txt", required=False), "")
        prices_row1 = self._find_file_row(tok_txt1, "prices.csv")
        self.assertIn(f"{exact_role} [+why]", prices_row1)

        rc_chk1, _, err_chk1 = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk1, 0, msg=err_chk1)
        self.assertNotIn("[WARN: BUDGET_OVERAGE] 'prices.csv'", err_chk1)

        over_role = "O" * (b_hard + 25)
        self._replace_row_role(tok_path, "prices.csv", f"{over_role} [+why]")
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        with mock.patch.object(ts, "_confirm_interactive_tty_override", return_value=True):
            rc_ov, _, err_ov = self._run_cli([str(repo), "--override-budget", "prices.csv"])
            self.assertEqual(rc_ov, 0, msg=err_ov)

        tok_ov = tok_path.read_text(encoding="utf-8")
        ov_row = self._find_file_row(tok_ov, "prices.csv")
        m_ov = ts.RE_OVRD_TAG.search(ov_row)
        self.assertIsNotNone(m_ov)
        assert m_ov is not None
        ov_tag = f"[#ovrd:{m_ov.group(1)}]"
        self.assertIn("[+why]", ov_row)

        rc_chk_ov, _, err_chk_ov = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk_ov, 0, msg=err_chk_ov)
        self.assertNotIn("BUDGET_OVERAGE", err_chk_ov)

        why_path.unlink()
        rc_sync_del, _, err_sync_del = self._run_cli([str(repo), "--sync"])
        self.assertEqual(rc_sync_del, 0, msg=err_sync_del)
        self.assertNotIn("INVALID_OVRD_STRIPPED", err_sync_del)
        self.assertNotIn("BUDGET_OVERAGE", err_sync_del)

        tok_after_del = tok_path.read_text(encoding="utf-8")
        del_row = self._find_file_row(tok_after_del, "prices.csv")
        self.assertNotIn("[+why]", del_row)
        self.assertIn(ov_tag, del_row)

        rc_chk_del, _, err_chk_del = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk_del, 0, msg=err_chk_del)
        self.assertNotIn("BUDGET_OVERAGE", err_chk_del)

    def test_02_conditional_shard_and_root_state_root_coupling_and_staged_gate(self) -> None:
        repo = self.tmp_dir / "t2_repo"
        repo.mkdir()
        has_git = shutil.which("git") is not None
        if has_git:
            self._init_git_repo(repo)

        (repo / "prices.csv").write_bytes(b"sku,price\nSKU-1,10.00\n")
        sub_dir = repo / "sub"
        sub_dir.mkdir()
        (sub_dir / "data.json").write_bytes(b'{"voltage": 24, "mode": "safe"}\n')
        fn_lines: List[str] = []
        for idx in range(80):
            fn_lines.append(f"def fn_{idx}(x: int) -> int:\n    return x + {idx}\n")
        (sub_dir / "funcs.py").write_bytes("\n".join(fn_lines).encode("utf-8"))

        self.assertEqual(self._run_cli([str(repo), "--init"])[0], 0)
        self._hydrate_all_shards(
            repo,
            topology_edge="sub/funcs.py::fn_0 -> TOKENME.txt::[FILES] : Entrypoint",
        )
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        child_shard = sub_dir / "TOKENME.sub.txt"
        self.assertTrue(child_shard.is_file())

        root_why = repo / "prices.csv.why.txt"
        root_why.write_bytes(
            (
                "# TOKENME WHY SIDECAR | TARGET: prices.csv\n"
                "| Anchor | Class | Constraint & Causal Rationale | Authority / Clear_Condition |\n"
                "| :--- | :--- | :--- | :--- |\n"
                "| `@SKU-1` | `INVARIANT` | Contract floor price; do not discount. | Finance |\n"
            ).encode("utf-8")
        )
        child_why = sub_dir / "data.json.why.txt"
        child_why.write_bytes(
            (
                "# TOKENME WHY SIDECAR | TARGET: sub/data.json\n"
                "| Anchor | Class | Constraint & Causal Rationale | Authority / Clear_Condition |\n"
                "| :--- | :--- | :--- | :--- |\n"
                "| `voltage` | `INVARIANT` | Relay coil rated strictly for 24V DC. | Hardware Spec |\n"
            ).encode("utf-8")
        )

        rc_sync, _, err_sync = self._run_cli([str(repo), "--sync"])
        self.assertEqual(rc_sync, 0, msg=err_sync)
        rc_chk0, _, err_chk0 = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk0, 0, msg=err_chk0)

        root_why_before = root_why.read_text(encoding="utf-8")
        root_why.write_bytes(
            root_why_before.replace("do not discount.", "do not discount below floor.").encode("utf-8")
        )
        rc_root_drift, _, err_root_drift = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_root_drift, 2)
        self.assertIn("STATE_ROOT mismatch", err_root_drift)
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        self.assertEqual(self._run_cli([str(repo), "--check"])[0], 0)

        child_why_before = child_why.read_text(encoding="utf-8")
        child_why.write_bytes(
            child_why_before.replace("24V DC.", "24V DC nominal.").encode("utf-8")
        )
        rc_child_drift, _, err_child_drift = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_child_drift, 2)
        self.assertIn("sub/TOKENME.sub.txt", err_child_drift)
        self.assertIn("STATE_ROOT mismatch", err_child_drift)
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        self.assertEqual(self._run_cli([str(repo), "--check"])[0], 0)

        if has_git:
            self._git(repo, ["add", "-A"])
            self._git(repo, ["rm", "--cached", "prices.csv.why.txt"])
            rc_st_fail, _, err_st_fail = self._run_cli([str(repo), "--check", "--staged"])
            self.assertEqual(rc_st_fail, 2)
            self.assertIn("UNSTAGED_INDEXED_FILE", err_st_fail)
            self.assertIn("prices.csv.why.txt", err_st_fail)

            self._git(repo, ["add", "-A"])
            rc_st_ok, out_st_ok, err_st_ok = self._run_cli([str(repo), "--check", "--staged"])
            self.assertEqual(rc_st_ok, 0, msg=err_st_ok)
            self.assertIn("CLEAN", out_st_ok)

    def test_03_soft_why_anchor_drift_orphaned_anchor_target_mismatch_and_headless_ack(self) -> None:
        repo = self.tmp_dir / "t3_repo"
        repo.mkdir()
        (repo / "app.py").write_bytes(b"def run() -> int:\n    return 1\n")
        csv_path = repo / "prices.csv"
        csv_path.write_bytes(b"sku,name,price\nSKU-410,Solenoid,\nSKU-411,Valve,12.00\n")

        self.assertEqual(self._run_cli([str(repo), "--init"])[0], 0)
        self._hydrate_all_shards(
            repo,
            topology_edge="app.py::run -> TOKENME.txt::[FILES] : Entrypoint",
        )
        why_path = repo / "prices.csv.why.txt"
        why_path.write_bytes(
            (
                "# TOKENME WHY SIDECAR | TARGET: prices.csv\n"
                "| Anchor | Class | Constraint & Causal Rationale | Authority / Clear_Condition |\n"
                "| :--- | :--- | :--- | :--- |\n"
                "| `@SKU-410` | `TOMBSTONE` | Keep blank until vendor quote arrives. | Ops Review |\n"
            ).encode("utf-8")
        )
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        self.assertEqual(self._run_cli([str(repo), "--check"])[0], 0)

        m_sig0 = ts.RE_SIG_TAG.search(why_path.read_text(encoding="utf-8"))
        self.assertIsNotNone(m_sig0)
        assert m_sig0 is not None
        sig0 = m_sig0.group(1)

        csv_path.write_bytes(b"sku,name,price\nSKU-410,Solenoid,25.00\nSKU-411,Valve,12.00\n")
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        self.assertIn(f"[#sig:{sig0}]", why_path.read_text(encoding="utf-8"))

        rc_chk_drift, _, err_chk_drift = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk_drift, 2)
        self.assertIn("WHY_ANCHOR_DRIFT", err_chk_drift)

        rc_tri, out_tri, _ = self._run_cli([str(repo), "--triage"])
        self.assertEqual(rc_tri, 0)
        self.assertIn("WHY_ANCHOR_DRIFT", out_tri)

        rc_ack1, _, err_ack1 = self._run_cli([str(repo), "--ack", "prices.csv"])
        self.assertEqual(rc_ack1, 0, msg=err_ack1)
        self.assertEqual(self._run_cli([str(repo), "--check"])[0], 0)
        m_sig1 = ts.RE_SIG_TAG.search(why_path.read_text(encoding="utf-8"))
        self.assertIsNotNone(m_sig1)
        assert m_sig1 is not None
        self.assertNotEqual(sig0, m_sig1.group(1))

        csv_path.write_bytes(b"sku,name,price\nSKU-410,Solenoid,31.50\nSKU-411,Valve,12.00\n")
        rc_ack2, _, err_ack2 = self._run_cli([str(repo), "--ack", "prices.csv.why.txt"])
        self.assertEqual(rc_ack2, 0, msg=err_ack2)
        self.assertEqual(self._run_cli([str(repo), "--check"])[0], 0)

        csv_path.write_bytes(b"sku,name,price\nSKU-411,Valve,12.00\n")
        rc_tri_orp, out_tri_orp, _ = self._run_cli([str(repo), "--triage"])
        self.assertEqual(rc_tri_orp, 0)
        self.assertIn("ORPHANED_WHY_ANCHOR", out_tri_orp)

        rc_chk_orp, _, err_chk_orp = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk_orp, 2)
        self.assertIn("ORPHANED_WHY_ANCHOR", err_chk_orp)

        rc_ack_orp, _, err_ack_orp = self._run_cli([str(repo), "--ack", "prices.csv"])
        self.assertEqual(rc_ack_orp, 2)
        self.assertIn("[WHY ACK REJECTED]", err_ack_orp)

        csv_path.write_bytes(b"sku,name,price\nSKU-410,Solenoid,31.50\nSKU-411,Valve,12.00\n")
        why_path.write_bytes(
            (
                "# TOKENME WHY SIDECAR | TARGET: wrong.csv\n"
                "| Anchor | Class | Constraint & Causal Rationale | Authority / Clear_Condition |\n"
                "| :--- | :--- | :--- | :--- |\n"
                "| `@SKU-410` | `INVARIANT` | Wrong target header. | Ops |\n"
            ).encode("utf-8")
        )
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        rc_chk_hdr, _, err_chk_hdr = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk_hdr, 2)
        self.assertIn("TARGET mismatch", err_chk_hdr)

        why_path.write_bytes(
            (
                "# TOKENME WHY SIDECAR | TARGET: prices.csv\n"
                "| Anchor | Class | Constraint & Causal Rationale | Authority / Clear_Condition |\n"
                "| :--- | :--- | :--- | :--- |\n"
            ).encode("utf-8")
        )
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        rc_chk_empty, _, err_chk_empty = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk_empty, 2)
        self.assertIn("at least one constraint row", err_chk_empty)

    def test_04_human_locked_headless_rejection_and_csprng_tty_approval(self) -> None:
        repo = self.tmp_dir / "t4_repo"
        repo.mkdir()
        (repo / "app.py").write_bytes(b"def run() -> int:\n    return 1\n")
        csv_path = repo / "prices.csv"
        csv_path.write_bytes(b"sku,price\nSKU-410,99.00\n")

        self.assertEqual(self._run_cli([str(repo), "--init"])[0], 0)
        self._hydrate_all_shards(
            repo,
            topology_edge="app.py::run -> TOKENME.txt::[FILES] : Entrypoint",
        )
        why_path = repo / "prices.csv.why.txt"
        why_path.write_bytes(
            (
                "# TOKENME WHY SIDECAR | TARGET: prices.csv\n"
                "| Anchor | Class | Constraint & Causal Rationale | Authority / Clear_Condition |\n"
                "| :--- | :--- | :--- | :--- |\n"
                "| `@SKU-410` | `INVARIANT` | Regulatory cap price; never alter autonomously. | HUMAN_LOCKED (VP Finance) |\n"
            ).encode("utf-8")
        )
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        self.assertEqual(self._run_cli([str(repo), "--check"])[0], 0)

        csv_path.write_bytes(b"sku,price\nSKU-410,120.00\n")

        rc_tri, out_tri, _ = self._run_cli([str(repo), "--triage"])
        self.assertEqual(rc_tri, 0)
        self.assertIn("VERIFY_WHY_INVARIANT", out_tri)

        rc_chk, _, err_chk = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk, 2)
        self.assertIn("VERIFY_WHY_INVARIANT", err_chk)

        why_snap = why_path.read_bytes()
        tok_snap = (repo / "TOKENME.txt").read_bytes()

        proc = subprocess.run(
            [sys.executable, str(SCRIPT_PATH), str(repo), "--ack", "prices.csv"],
            input="ABCD\n",
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(proc.returncode, 2)
        self.assertIn("[WHY ACK REJECTED]", proc.stderr)
        self.assertEqual(why_path.read_bytes(), why_snap)
        self.assertEqual((repo / "TOKENME.txt").read_bytes(), tok_snap)

        with mock.patch.object(ts, "_confirm_interactive_tty_why_ack", return_value=False):
            rc_deny, _, _ = self._run_cli([str(repo), "--ack", "prices.csv"])
            self.assertEqual(rc_deny, 2)
        self.assertEqual(why_path.read_bytes(), why_snap)
        self.assertEqual((repo / "TOKENME.txt").read_bytes(), tok_snap)

        with mock.patch.object(ts, "_confirm_interactive_tty_why_ack", return_value=True):
            rc_ok, _, err_ok = self._run_cli([str(repo), "--ack", "prices.csv"])
            self.assertEqual(rc_ok, 0, msg=err_ok)
        self.assertNotEqual(why_path.read_bytes(), why_snap)
        self.assertEqual(self._run_cli([str(repo), "--check"])[0], 0)

        err_mismatch = io.StringIO()
        out_mismatch = io.StringIO()
        # Why ExitStack: Multi-line parenthesized `with (...)` syntax requires Python >= 3.10; ExitStack preserves Python 3.9 compatibility.
        with contextlib.ExitStack() as stack:
            stack.enter_context(mock.patch.object(sys.stdin, "isatty", return_value=True))
            stack.enter_context(mock.patch.object(sys.stdout, "isatty", return_value=True))
            stack.enter_context(mock.patch.object(ts.secrets, "choice", side_effect=["A", "B", "C", "D"]))
            stack.enter_context(mock.patch("builtins.open", return_value=io.StringIO("WXYZ\n")))
            stack.enter_context(contextlib.redirect_stdout(out_mismatch))
            stack.enter_context(contextlib.redirect_stderr(err_mismatch))
            ok_mismatch = ts._prompt_tty_csprng_challenge(
                "[HUMAN_LOCKED WHY ACK]",
                "re-lock constraints",
                "[WHY ACK REJECTED]",
                "[WHY ACK ABORTED]",
                "TTY required",
            )
        self.assertFalse(ok_mismatch)
        self.assertIn("[WHY ACK ABORTED]", err_mismatch.getvalue())

        err_match = io.StringIO()
        out_match = io.StringIO()
        with contextlib.ExitStack() as stack:
            stack.enter_context(mock.patch.object(sys.stdin, "isatty", return_value=True))
            stack.enter_context(mock.patch.object(sys.stdout, "isatty", return_value=True))
            stack.enter_context(mock.patch.object(ts.secrets, "choice", side_effect=["A", "B", "C", "D"]))
            stack.enter_context(mock.patch("builtins.open", return_value=io.StringIO("ABCD\n")))
            stack.enter_context(contextlib.redirect_stdout(out_match))
            stack.enter_context(contextlib.redirect_stderr(err_match))
            ok_match = ts._prompt_tty_csprng_challenge(
                "[HUMAN_LOCKED WHY ACK]",
                "re-lock constraints",
                "[WHY ACK REJECTED]",
                "[WHY ACK ABORTED]",
                "TTY required",
            )
        self.assertTrue(ok_match)
        self.assertIn("[ABCD]", out_match.getvalue())

    def test_05_transient_advisory_and_cross_file_check_watch(self) -> None:
        repo = self.tmp_dir / "t5_repo"
        repo.mkdir()
        (repo / "app.py").write_bytes(b"def run() -> int:\n    return 1\n")
        (repo / "prices.csv").write_bytes(b"sku,price\nSKU-410,\n")
        bom_dir = repo / "bom"
        bom_dir.mkdir()
        parts_csv = bom_dir / "parts.csv"
        parts_csv.write_bytes(b"part,cost\nVALVE-12V,14.50\n")

        self.assertEqual(self._run_cli([str(repo), "--init"])[0], 0)
        self._hydrate_all_shards(
            repo,
            topology_edge="app.py::run -> TOKENME.txt::[FILES] : Entrypoint",
        )
        why_path = repo / "prices.csv.why.txt"
        why_path.write_bytes(
            (
                "# TOKENME WHY SIDECAR | TARGET: prices.csv\n"
                "| Anchor | Class | Constraint & Causal Rationale | Authority / Clear_Condition |\n"
                "| :--- | :--- | :--- | :--- |\n"
                "| `@SKU-410` | `TRANSIENT` | Price pending solenoid BOM update; do not zero-fill. | `Check: bom/parts.csv::@VALVE-12V` (retire once priced) |\n"
            ).encode("utf-8")
        )

        rc_sync, _, err_sync = self._run_cli([str(repo), "--sync"])
        self.assertEqual(rc_sync, 0, msg=err_sync)
        self.assertRegex(
            why_path.read_text(encoding="utf-8"),
            r"`Check: bom/parts\.csv::@VALVE-12V` `\[#check_sig:[0-9a-f]{6}\]`",
        )

        rc_chk0, _, err_chk0 = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk0, 0, msg=err_chk0)

        rc_tri0, out_tri0, _ = self._run_cli([str(repo), "--triage"])
        self.assertEqual(rc_tri0, 0)
        self.assertIn("ACTIVE_TRANSIENT_HOLD (ADVISORY)", out_tri0)
        self.assertEqual(self._run_cli([str(repo), "--triage", "--check"])[0], 0)

        parts_csv.write_bytes(b"part,cost\nVALVE-12V,18.75\n")
        self.assertEqual(self._run_cli([str(repo), "--ack", "bom/parts.csv"])[0], 0)
        rc_tri1, out_tri1, _ = self._run_cli([str(repo), "--triage"])
        self.assertEqual(rc_tri1, 0)
        self.assertIn("TRANSIENT_CHECK_TRIGGERED", out_tri1)
        self.assertEqual(self._run_cli([str(repo), "--triage", "--check"])[0], 2)

        rc_chk1, _, err_chk1 = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk1, 2)
        self.assertIn("TRANSIENT_CHECK_TRIGGERED", err_chk1)

        rc_ack, _, err_ack = self._run_cli([str(repo), "--ack", "prices.csv"])
        self.assertEqual(rc_ack, 0, msg=err_ack)
        self.assertEqual(self._run_cli([str(repo), "--check"])[0], 0)

    def test_06_svg_elementtree_geometry_normalization_vs_inkscape_metadata_churn(self) -> None:
        repo = self.tmp_dir / "t6_repo"
        repo.mkdir()
        (repo / "app.py").write_bytes(b"def run() -> int:\n    return 1\n")
        svg_path = repo / "logo.svg"
        base_svg = (
            '<svg xmlns="http://www.w3.org/2000/svg" width="100" height="50">\n'
            '  <path id="slot_a" d="M0 0 L10 0 L10 5 L0 5 Z" fill="none" stroke="#000"/>\n'
            '  <text id="label_1" x="5" y="25">24V</text>\n'
            "</svg>\n"
        )
        svg_path.write_bytes(base_svg.encode("utf-8"))

        self.assertEqual(self._run_cli([str(repo), "--init"])[0], 0)
        self._hydrate_all_shards(
            repo,
            topology_edge="app.py::run -> TOKENME.txt::[FILES] : Entrypoint",
        )
        why_path = repo / "logo.svg.why.txt"
        why_path.write_bytes(
            (
                "# TOKENME WHY SIDECAR | TARGET: logo.svg\n"
                "| Anchor | Class | Constraint & Causal Rationale | Authority / Clear_Condition |\n"
                "| :--- | :--- | :--- | :--- |\n"
                "| `*` | `INVARIANT` | Overall laser-cut envelope locked to fixture. | HUMAN_LOCKED |\n"
                "| `#slot_a` | `INVARIANT` | Kerf-compensated 10x5mm mounting slot. | HUMAN_LOCKED |\n"
            ).encode("utf-8")
        )
        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        self.assertEqual(self._run_cli([str(repo), "--check"])[0], 0)

        tok_before = (repo / "TOKENME.txt").read_text(encoding="utf-8")
        row_before = self._find_file_row(tok_before, "logo.svg")
        sig_before = [c.strip() for c in row_before[1:-1].split("|")][2].strip("`").split(":")[1]

        churned_svg = (
            '<svg xmlns="http://www.w3.org/2000/svg"\n'
            '     xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape"\n'
            '     xmlns:sodipodi="http://sodipodi.sourceforge.net/DTD/sodipodi-0.dtd"\n'
            '     xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"\n'
            '     xmlns:dc="http://purl.org/dc/elements/1.1/"\n'
            '     width="100" height="50"\n'
            '     inkscape:zoom="2.5"\n'
            '     sodipodi:docname="logo.svg">\n'
            "  <!-- Exported from Inkscape 1.3 -->\n"
            "  <title>Logo Drawing</title>\n"
            "  <desc>Revision 2 viewport save</desc>\n"
            '  <sodipodi:namedview id="base" inkscape:cx="50" inkscape:cy="25"/>\n'
            "  <metadata><rdf:RDF><dc:title>Logo</dc:title></rdf:RDF></metadata>\n"
            '  <path id="slot_a" d="M0 0 L10 0 L10 5 L0 5 Z" fill="none" stroke="#000" inkscape:label="slot"/>\n'
            '  <text id="label_1" x="5" y="25" xml:space="preserve">24V</text>\n'
            "</svg>\n"
        )
        svg_path.write_bytes(churned_svg.encode("utf-8"))

        rc_tri_clean, out_tri_clean, _ = self._run_cli([str(repo), "--triage"])
        self.assertEqual(rc_tri_clean, 0)
        self.assertIn("STATE: CLEAN | ITEMS: 0", out_tri_clean)

        self.assertEqual(self._run_cli([str(repo), "--sync"])[0], 0)
        tok_after = (repo / "TOKENME.txt").read_text(encoding="utf-8")
        row_after = self._find_file_row(tok_after, "logo.svg")
        sig_after = [c.strip() for c in row_after[1:-1].split("|")][2].strip("`").split(":")[1]
        self.assertEqual(sig_before, sig_after)
        self.assertNotIn("[SIG_DRIFT:", row_after)
        self.assertEqual(self._run_cli([str(repo), "--check"])[0], 0)

        mutated_svg = churned_svg.replace("M0 0 L10 0 L10 5 L0 5 Z", "M0 0 L12 0 L12 5 L0 5 Z")
        svg_path.write_bytes(mutated_svg.encode("utf-8"))

        rc_tri_mut, out_tri_mut, _ = self._run_cli([str(repo), "--triage"])
        self.assertEqual(rc_tri_mut, 0)
        self.assertIn("VERIFY_WHY_INVARIANT", out_tri_mut)

        rc_chk_mut, _, err_chk_mut = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk_mut, 2)
        self.assertIn("VERIFY_WHY_INVARIANT", err_chk_mut)

        malformed_sigs = ts.compute_svg_geometry_sigs("<svg><path d='M0 0' ")
        self.assertIn("*", malformed_sigs)
        self.assertEqual(len(malformed_sigs["*"]), 6)

    def test_07_dual_sidecar_cold_payload_skim_and_why_coexistence(self) -> None:
        repo = self.tmp_dir / "t7_repo"
        repo.mkdir()
        has_git = shutil.which("git") is not None
        if has_git:
            self._init_git_repo(repo)

        (repo / "app.py").write_bytes(b"def main() -> int:\n    return 0\n")
        self._write_flat_pdf(repo / "manual.pdf", pages=6, tag=b"safety_v1")

        self.assertEqual(self._run_cli([str(repo), "--init"])[0], 0)
        self._hydrate_all_shards(
            repo,
            topology_edge="app.py::main -> TOKENME.txt::[FILES] : Entrypoint",
        )
        (repo / "manual.pdf.why.txt").write_bytes(
            (
                "# TOKENME WHY SIDECAR | TARGET: manual.pdf\n"
                "| Anchor | Class | Constraint & Causal Rationale | Authority / Clear_Condition |\n"
                "| :--- | :--- | :--- | :--- |\n"
                "| `*` | `INVARIANT` | UL-certified compliance manual; never re-compress or alter pages. | HUMAN_LOCKED |\n"
            ).encode("utf-8")
        )

        rc_sync, _, err_sync = self._run_cli([str(repo), "--sync"])
        self.assertEqual(rc_sync, 0, msg=err_sync)
        tok_txt = (repo / "TOKENME.txt").read_text(encoding="utf-8")
        pdf_row = self._find_file_row(tok_txt, "manual.pdf")
        self.assertIn("`[COLD_PAYLOAD]`", pdf_row)
        self.assertIn("[+why]", pdf_row)

        rc_chk, out_chk, err_chk = self._run_cli([str(repo), "--check"])
        self.assertEqual(rc_chk, 0, msg=err_chk)
        self.assertIn("CLEAN", out_chk)

        if has_git:
            self._git(repo, ["add", "-A"])
            rc_st, out_st, err_st = self._run_cli([str(repo), "--check", "--staged"])
            self.assertEqual(rc_st, 0, msg=err_st)
            self.assertIn("CLEAN", out_st)


if __name__ == "__main__":
    unittest.main(verbosity=2)
