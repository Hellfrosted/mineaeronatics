"""Tests for offline performance receipt extraction."""
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / 'tools/perf-gate.py'
SPEC = importlib.util.spec_from_file_location('perf_gate', TOOL)
if SPEC is None or SPEC.loader is None:
    raise ImportError('cannot load perf-gate.py')
perf_gate = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(perf_gate)

CLIENT_LINES = [
    '[29Dec2026 14:00:00.000] [main/INFO] [App/]: starting',
    '[29Dec2026 14:00:30.500] [main/INFO] [swiftboot/]: Main menu ready',
    '[29Dec2026 14:01:00.250] [main/INFO] [swiftboot/]: All resources loaded',
    '[29Dec2026 14:01:02.000] [main/WARN] [ModernFix/]: Game took 276.039 seconds',
    '[29Dec2026 14:01:02.100] [Worker/WARN] [ModelLoader/]: Exception loading blockstate '
    "definition: 'mod:blockstates/a.json' missing model for variant: 'mod:a#x=1'",
    "[29Dec2026 14:01:02.200] [Worker/WARN] [ModelLoader/]: Exception loading blockstate "
    "definition: 'mod:blockstates/b.json' missing model for variant: 'mod:b#x=1'",
    '[29Dec2026 14:01:02.300] [main/ERROR] [Mixin Helper/]: [MixinHelper] Failed to get '
    'field MixinConfig.server: server',
    '[29Dec2026 14:01:02.400] [main/WARN] [Mixin Helper/]: [MixinHelper] Failed to record '
    'config: bad cast',
    '[29Dec2026 14:01:02.500] [main/INFO] [Mixin Helper/]: [MixinHelper] Blacklisted mixin: '
    'a.b.C from x.json',
    '[29Dec2026 14:01:02.600] [main/INFO] [Mixin Helper/]: [MixinHelper] Blacklisted 1 '
    'mixin(s) total.',
    '[29Dec2026 14:01:02.700] [main/INFO] [Mixin Helper/]: [MixinHelper] Audit report '
    'written to report.json',
    '[29Dec2026 14:01:03.000] [main/ERROR] [mixin/]: InjectionError: Critical injection '
    'failure in Foo',
    '[29Dec2026 14:01:04.000] [main/WARN] [swiftboot/]: Skipped a patch of bar',
    '[29Dec2026 14:01:04.500] [main/WARN] [swiftboot/]: Skipped a patch of bar',
    '[29Dec2026 14:01:05.000] [main/WARN] [swiftboot/]: Could not patch baz',
]

SERVER_LINES = [
    '[29Dec2026 13:55:55.000] [main/INFO] [App/]: starting',
    '[29Dec2026 13:55:56.000] [main/INFO] [ModernFix/]: Initial datapack load took 10.79 s',
    '[29Dec2026 13:58:26.356] [Server thread/INFO] [DedicatedServer/]: Done (151.356s)! '
    'For help, type "help"',
    '[29Dec2026 13:58:26.500] [Server thread/WARN] [ModernFix/]: Dedicated server took '
    '279.468 seconds to load',
    '[29Dec2026 14:00:20.000] [Server thread/INFO] [MinecraftServer/]: Stopping server',
    '[29Dec2026 14:00:25.000] [Server thread/INFO] [ChunkStorage/]: All chunks are saved',
    '[29Dec2026 14:00:26.000] [main/INFO] [Mixin Helper/]: [MixinHelper] Audit report '
    'written to report.json',
]


class PerfGateTest(unittest.TestCase):
    def write(self, root, name, lines):
        path = root / name
        path.write_text('\n'.join(lines) + '\n', encoding='utf-8')
        return path

    def test_client_extraction(self):
        with tempfile.TemporaryDirectory() as tmp:
            log = self.write(Path(tmp), 'client.log', CLIENT_LINES)
            report = perf_gate.analyze_log(log, 'client')
        self.assertEqual(report['log_lines'], len(CLIENT_LINES))
        self.assertAlmostEqual(report['modernfix_game_seconds'], 276.039)
        self.assertEqual(report['all_resources_loaded'], True)
        self.assertAlmostEqual(report['all_resources_loaded_elapsed_seconds'], 60.25)
        self.assertAlmostEqual(report['swiftboot_menu_elapsed_seconds'], 30.5)
        self.assertEqual(report['missing_model_warnings'], 2)
        self.assertEqual(report['blockstate_exception_lines'], 2)
        self.assertEqual(report['mixinhelper_field_errors'], 1)
        self.assertEqual(report['mixinhelper_record_failures'], 1)
        self.assertEqual(report['mixinhelper_blacklisted_mixin_lines'], 2)
        self.assertEqual(report['mixinhelper_audit_report_written'], True)
        self.assertEqual(report['mixin_errors'], 1)
        self.assertEqual(report['swiftboot_warning_count'], 3)
        self.assertEqual(len(report['swiftboot_warnings']), 2)

    def test_server_extraction(self):
        with tempfile.TemporaryDirectory() as tmp:
            log = self.write(Path(tmp), 'server.log', SERVER_LINES)
            report = perf_gate.analyze_log(log, 'server')
        self.assertAlmostEqual(report['boot_done_seconds'], 151.356)
        self.assertAlmostEqual(report['modernfix_server_seconds'], 279.468)
        self.assertEqual(report['initial_datapack_load_seconds'], [10.79])
        self.assertEqual(report['clean_stop'], True)
        self.assertAlmostEqual(report['done_to_saved_seconds'], 118.644)
        self.assertEqual(report['mixin_errors'], 0)
        self.assertEqual(report['mixinhelper_audit_report_written'], True)

    def test_missing_stop_is_not_clean_head(self):
        report = perf_gate.analyze_lines(SERVER_LINES[:4], 'server')
        self.assertEqual(report['clean_stop'], False)

    def test_cli_report_only_and_gate(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            client = self.write(root, 'client.log', CLIENT_LINES)
            server = self.write(root, 'server.log', SERVER_LINES)
            output = root / 'receipt.json'
            result = subprocess.run(
                [
                    sys.executable,
                    str(TOOL),
                    '--client-log',
                    str(client),
                    '--server-log',
                    str(server),
                    '--meta',
                    'pack-sha=01dc140',
                    '--meta',
                    'warm=true',
                    '--output',
                    str(output),
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            receipt = json.loads(output.read_text(encoding='utf-8'))
            self.assertEqual(receipt['schema_version'], 1)
            self.assertEqual(receipt['meta'], {'pack-sha': '01dc140', 'warm': 'true'})
            self.assertTrue(receipt['issues'])
            gated = subprocess.run(
                [sys.executable, str(TOOL), '--client-log', str(client), '--fail-on-issues'],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(gated.returncode, 1)
            self.assertIn('mixin failure', gated.stderr)
            budget = subprocess.run(
                [
                    sys.executable,
                    str(TOOL),
                    '--server-log',
                    str(server),
                    '--max-server-done-seconds',
                    '100',
                    '--fail-on-issues',
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(budget.returncode, 1)
            self.assertIn('exceeds budget', budget.stderr)


if __name__ == '__main__':
    unittest.main()
