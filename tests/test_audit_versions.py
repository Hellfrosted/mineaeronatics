"""Tests for the upstream version audit's selection logic.

The selection rules are the only non-trivial part of the tool: which version counts as the
newest one a pack on 1.21.1/NeoForge could adopt. These run offline with synthetic data.
"""
import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location('audit_versions', ROOT / 'tools' / 'audit-versions.py')
if SPEC is None or SPEC.loader is None:
    raise ImportError('cannot load audit-versions module')
audit_versions = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(audit_versions)


def version(vid, number, dates, game=('1.21.1',), loaders=('neoforge',), kind='release'):
    return {'id': vid, 'version_number': number, 'game_versions': list(game),
            'loaders': list(loaders), 'version_type': kind, 'date_published': dates}


class NewestForTargetTest(unittest.TestCase):

    def pick(self, versions):
        return audit_versions.newest_for_target(versions, '1.21.1', '1.21')

    def test_prefers_exact_mc_version_over_fallback(self):
        # Real CleanCut shape: a newer-published 1.21 build and an older 1.21.1 build.
        versions = [
            version('fGXWHwbm', '8.1.0+26.2-neoforge', '2026-09-15T00:00:00Z', game=('26.2',)),
            version('xorugkGv', '8.1.0+1.21.9-neoforge', '2026-09-15T00:00:00Z', game=('1.21.9',)),
            version('other', '8.1.0+1.21-neoforge', '2026-09-15T00:00:00Z', game=('1.21',)),
            version('pinned', '8.1.0+1.21.1-neoforge', '2026-09-15T00:00:00Z', game=('1.21.1',)),
        ]
        self.assertEqual(self.pick(versions)['id'], 'pinned')

    def test_newest_publication_wins_within_exact_matches(self):
        versions = [
            version('old', '1.0.0', '2026-01-01T00:00:00Z'),
            version('new', '0.9.0', '2026-06-01T00:00:00Z'),
        ]
        self.assertEqual(self.pick(versions)['id'], 'new')

    def test_ignores_other_loaders_and_game_versions(self):
        versions = [
            version('fabric-only', '9.0.0', '2026-09-01T00:00:00Z', loaders=('fabric',)),
            version('wrong-mc', '9.0.0', '2026-09-01T00:00:00Z', game=('1.20.1',)),
            version('good', '1.0.0', '2026-01-01T00:00:00Z'),
        ]
        self.assertEqual(self.pick(versions)['id'], 'good')

    def test_checks_iris_shader_against_shader_loader_not_neoforge(self):
        versions = [
            version('other', 'newer-optifine-only', '2026-09-01T00:00:00Z', loaders=('optifine',)),
            version('shader', 'r5.9.3', '2026-08-01T00:00:00Z', loaders=('iris', 'optifine')),
        ]
        self.assertEqual(audit_versions.newest_for_target(versions, loader='iris')['id'], 'shader')
        self.assertIsNone(self.pick(versions))

    def test_falls_back_when_only_prefix_version_exists(self):
        versions = [version('prefix', '1.0.0+1.21', '2026-01-01T00:00:00Z', game=('1.21',))]
        self.assertEqual(self.pick(versions)['id'], 'prefix')

    def test_returns_none_when_nothing_matches(self):
        versions = [version('nope', '1.0.0', '2026-01-01T00:00:00Z', game=('1.19.2',))]
        self.assertIsNone(self.pick(versions))

    def test_handles_empty_list(self):
        self.assertIsNone(self.pick([]))


class ReportExitCodeTest(unittest.TestCase):

    def test_behind_yields_failure(self):
        rows = [{'status': 'behind', 'name': 'X', 'pinned': 'a', 'filename': 'x.jar',
                 'latest': '1.1', 'latest_type': 'release', 'latest_date': '2026-01-01'}]
        self.assertEqual(audit_versions.report(rows), 1)

    def test_all_current_yields_success(self):
        rows = [{'status': 'current', 'name': 'X', 'pinned': 'a', 'filename': 'x.jar'}]
        self.assertEqual(audit_versions.report(rows), 0)

    def test_unchecked_mods_do_not_fail_the_run(self):
        rows = [{'status': 'current', 'name': 'A', 'pinned': 'a', 'filename': 'a.jar'},
                {'status': 'not-modrinth', 'name': 'B', 'pinned': None, 'filename': 'b.jar'}]
        self.assertEqual(audit_versions.report(rows), 0)


if __name__ == '__main__':
    unittest.main()
