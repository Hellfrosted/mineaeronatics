"""Run with the candidate-intake launcher Python and MINEA_ARTIFACT_ROOT set."""

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile

import trial


class ReceiptTest(unittest.TestCase):
    def test_current_receipt_requires_current_pin_bytes_and_sides(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            jar = out / "candidate.jar"
            jar.write_bytes(b"exact candidate")
            spec = {"file": jar.name, "hash": {"sha512": trial.digest(jar)}}
            plan = dict(spec, staged_sides=["client", "server"])
            pin = out / "pin.json"
            receipt = out / "completed.json"
            inputs = {"fingerprint": "current"}
            frozen = out / "server.zip"
            with ZipFile(frozen, "w"):
                pass

            def write_receipt(evidence, *, schema=2):
                pin.write_text(json.dumps(evidence))
                receipt.write_text(
                    json.dumps(
                        {
                            "schema": schema,
                            "row": 125,
                            "result": "pass",
                            "inputs": inputs,
                            "pin_sha256": trial.digest(pin, "sha256"),
                            "control_receipt": None,
                        }
                    )
                )

            with (
                patch.object(
                    trial, "overlay_plan", return_value=(plan, [(spec, jar)], ("client", "server"))
                ),
                patch.object(trial, "receipt_inputs", return_value=inputs),
                patch.object(trial, "ARTIFACTS", out),
                patch.object(trial, "FROZEN_SHA256", {frozen.name: trial.digest(frozen, "sha256")}),
            ):
                write_receipt(plan)
                trial.validate_receipt(out, 125)
                with self.assertRaisesRegex(ValueError, "not supported"):
                    trial.validate_receipt(out, 48)
                write_receipt(plan, schema=1)
                with self.assertRaisesRegex(ValueError, "stale or incomplete"):
                    trial.validate_receipt(out, 125)
                write_receipt(dict(plan, staged_sides=["server"]))
                with self.assertRaisesRegex(ValueError, "manifest differs"):
                    trial.validate_receipt(out, 125)
                write_receipt(plan)
                jar.write_bytes(b"modified candidate")
                with self.assertRaisesRegex(ValueError, "archive name/hash mismatch"):
                    trial.validate_receipt(out, 125)

    def test_new_overlays_stage_both_sides_and_run_the_registered_probe(self):
        for row, probe in [(92, "create_wings_plus_trial"), (146, "slice_and_dice_trial")]:
            with self.subTest(row=row), tempfile.TemporaryDirectory() as tmp:
                out = Path(tmp)
                client, server = out / "client", out / "server"
                plan, artifacts, sides = trial.overlay_plan(row)
                self.assertEqual(sides, ("client", "server"))
                with (
                    patch.object(trial, "stage_overlay") as stage,
                    patch.object(trial, probe) as run_probe,
                ):
                    trial.verified_overlay(row, out, client, server)
                spec, archive = artifacts[0]
                stage.assert_called_once_with(spec, archive, sides, client, server)
                run_probe.assert_called_once_with(out, client, server)
                self.assertEqual(json.loads((out / "pin.json").read_text()), plan)

    def test_launcher_fingerprint_tracks_paths_and_bytes(self):
        with tempfile.TemporaryDirectory() as tmp:
            cache = Path(tmp)
            root = cache / "shared-assets"
            root.mkdir()
            (cache / "assets").symlink_to(root, target_is_directory=True)
            original = root / "original"
            original.write_bytes(b"one")
            baseline = trial.launcher_tree_sha256(cache, "assets")
            original.write_bytes(b"two")
            self.assertNotEqual(baseline, trial.launcher_tree_sha256(cache, "assets"))
            original.write_bytes(b"one")
            self.assertEqual(baseline, trial.launcher_tree_sha256(cache, "assets"))
            renamed = original.rename(root / "renamed")
            self.assertNotEqual(baseline, trial.launcher_tree_sha256(cache, "assets"))
            original.symlink_to(renamed)
            with self.assertRaisesRegex(ValueError, "nested launcher symlink"):
                trial.launcher_tree_sha256(cache, "assets")
