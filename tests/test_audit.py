import json
import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from lsid_validation_claim_audit.audit import audit, claims, evidence, prose
from lsid_validation_claim_audit.phrases import LSIDVALIDATION, NOLSIDVALIDATION, GENERIC_NAMES, README_PROSE_BAN


class AuditTests(unittest.TestCase):
    def test_phrase_lists(self):
        self.assertEqual(hashlib.sha256("\n".join(LSIDVALIDATION).encode()).hexdigest(), "5b3d23ab31b6fa53a276711d0deca17138030a36fbc467c73777138373553019")
        self.assertEqual(hashlib.sha256("\n".join(NOLSIDVALIDATION).encode()).hexdigest(), "fb5885332856030470bb0aea5e9ac459a69a10056ec24669b12e08d3a7ad03ae")
        self.assertEqual(hashlib.sha256("\n".join(GENERIC_NAMES).encode()).hexdigest(), "648066ee192fd4746b5c2c18bb5f2c05e32a162ffbf9fcb4feea234809fb7b41")
        self.assertEqual((len(LSIDVALIDATION), len(NOLSIDVALIDATION), len(GENERIC_NAMES)), (50, 24, 24))
        for group in (LSIDVALIDATION, NOLSIDVALIDATION, GENERIC_NAMES):
            self.assertEqual(len(group), len(set(group)))
        self.assertFalse(set(LSIDVALIDATION) & set(NOLSIDVALIDATION))
        self.assertFalse((set(LSIDVALIDATION) | set(NOLSIDVALIDATION)) & set(GENERIC_NAMES))
        self.assertEqual(README_PROSE_BAN, LSIDVALIDATION + NOLSIDVALIDATION)
        self.assertTrue(all(any(y in n for y in LSIDVALIDATION) for n in NOLSIDVALIDATION))
        readme = (Path(__file__).resolve().parents[1] / 'README.md').read_text()
        self.assertTrue(all(x in readme for x in LSIDVALIDATION + NOLSIDVALIDATION))
        self.assertEqual(claims(prose(readme)), (False, False))

    def test_claims_and_fences(self):
        for phrase in LSIDVALIDATION:
            with self.subTest(phrase=phrase):
                self.assertTrue(claims(phrase)[0], phrase)
        for phrase in NOLSIDVALIDATION:
            with self.subTest(phrase=phrase):
                self.assertEqual(claims(phrase), (False, True), phrase)
        self.assertEqual(claims(prose('```\nvalidate lsid\n```\n\n`validate lsid`')), (True, False))
        self.assertEqual(claims(prose('~~~\nvalidate lsid\n~~~')), (False, False))

    def test_library_routes(self):
        for source in ('from idutils import is_lsid\nis_lsid(x)', 'from idutils import is_lsid as pred\npred(x)', 'import idutils as iu\niu.is_lsid(x)', 'import idutils\nidutils.is_lsid(x)'):
            self.assertTrue(evidence(source), source)
        for source in ('is_lsid(x)', 'obj.is_lsid(x)', 'from idutils import is_lsid\ndef is_lsid(x): pass\nis_lsid(x)', 'import idutils\nidutils = obj\nidutils.is_lsid(x)'):
            self.assertFalse(evidence(source), source)

        import re
        def predicate(value):
            return (value.startswith('urn:') and len(value) > 4) and re.match(r'urn:lsid:[^:]+(:[^:]+){2,3}$', value, re.I)
        self.assertIsInstance(predicate('urn:lsid:example.org:foo:123'), re.Match)
        self.assertIsNone(predicate('urn:lsid:example.org:foo'))
        self.assertIs(predicate('garbage'), False)

    def test_generic_routes(self):
        for name in GENERIC_NAMES:
            self.assertTrue(evidence('obj.' + name + '(x)'), name)
            self.assertTrue(evidence('from pkg import ' + name + ' as f\nf(x)'), name)
            self.assertFalse(evidence(name + '(x)'), name)
        self.assertTrue(evidence('obj = factory()\nobj.lsid_checker(x)'))
        for name in ('lsid', 'is_lsid', 'to_url', 'detect_identifier_schemes', 'normalize_pid', 'normalize_lsid', 'lsid_regexp'):
            self.assertFalse(evidence('obj.' + name + '(x)'), name)

    def test_non_evidence_and_findings(self):
        for source in ('import idutils\nidutils.normalize_lsid(x)', 'import idutils\nidutils.normalize_pid(x, "lsid")', 'import idutils\nidutils.to_url(x, "lsid")', 'import idutils\nidutils.detect_identifier_schemes(x)', 'from idutils import lsid_regexp\nlsid_regexp.match(x)', 'import idutils\nidutils.is_rfc3987_iri("lsid:2101.001")', 'import idutils\nidutils.is_handle(x)', 'import idutils\nidutils.is_isbn(x)', 'import idutils\nidutils.is_issn(x)', 'import re\nre.match("lsid", x)', 'import validators\nvalidators.url(x)', 'import stdnum\nstdnum.isbn.validate(x)', '"validate lsid" # obj.validate_lsid(x)', 'import subprocess\nsubprocess.run(["lsid-checker"])', 'def broken(:'):
            self.assertFalse(evidence(source), source)
        for source in ('len(value.split(".")) == 4', 'value.isdigit()', 'value.startswith("lsid:")', 'registry.lookup(value)', 'from idutils import is_lsid', 'idutils.is_lsid', 'import re\nre.search("x", value)', 'import re\nre.fullmatch("x", value)', 'import idutils\nidutils.is_url(value)', 'import idutils\nidutils.is_urn(value)', 'from idutils import is_lsid as pred\nwith resource() as pred:\n    pred(value)', 'from idutils import is_lsid\nis_lsid = value\nis_lsid(value)'):
            with self.subTest(source=source):
                self.assertFalse(evidence(source))
        for name in ('is_doi', 'is_ror', 'is_ark', 'is_hal', 'is_orcid', 'is_isni', 'is_urn', 'is_istc', 'is_cstr', 'is_wikidata', 'is_openalex', 'is_viaf', 'is_gnd', 'is_swh', 'is_rrid', 'is_pmid', 'is_pmcid', 'is_arxiv', 'is_ean', 'is_email', 'is_url'):
            with self.subTest(name=name):
                self.assertFalse(evidence('import idutils\nidutils.' + name + '(x)'))
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / 'README.md').write_text('validate lsid')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'HIGH')
            (root / 'one.py').write_text('import idutils')
            (root / 'two.py').write_text('idutils.is_lsid(x)')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'HIGH')
            (root / 'tests').mkdir()
            (root / 'tests/test_x.py').write_text('import idutils\nidutils.is_lsid(x)')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'MEDIUM')
            (root / 'app.py').write_text('import idutils\nidutils.is_lsid(x)')
            self.assertFalse(audit(root)['findings'])
            (root / 'README.md').write_text('does not validate lsid')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'HIGH')
            (root / 'app.py').unlink()
            self.assertFalse(audit(root)['findings'])

    def test_cli(self):
        def run(*args):
            return subprocess.run([sys.executable, '-m', 'lsid_validation_claim_audit', *args], text=True, capture_output=True)
        self.assertEqual(run('--version').stdout.strip(), '0.1.0')
        self.assertEqual(run('audit', '/not/a/real/path').returncode, 1)
        self.assertEqual(run('audit', '--bad').returncode, 1)
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / 'README.md').write_text('validate lsid')
            self.assertEqual(run('audit', d).returncode, 2)
            self.assertTrue(json.loads(run('audit', d, '--json').stdout)['findings'])
            self.assertEqual(run('audit', d, '--ignore', 'README').returncode, 0)
            (root / 'test_x.py').write_text('import idutils\nidutils.is_lsid(x)')
            self.assertEqual(run('audit', d).returncode, 0)
            self.assertEqual(run('audit', d, '--fail-on', 'medium').returncode, 2)
            self.assertIn('Documents:', run('audit', d, '--verbose').stdout)
        readme = (Path(__file__).resolve().parents[1] / 'README.md').read_text()
        prose_text = prose(readme)
        for value in ('lsid-validation-claim-audit', 'documented-lsid-validation-claim-false', 'documented-no-lsid-validation-claim-false'):
            self.assertIn(value, readme)
            self.assertNotIn(value, prose_text)
        self.assertEqual(run('audit', str(Path(__file__).resolve().parents[1])).returncode, 0)


if __name__ == '__main__':
    unittest.main()
