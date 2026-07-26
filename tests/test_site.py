import json
import html
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = Path('/root/campaign/jobs/suministros-ramos/company-manifest.json')
ASSET_MANIFEST = Path('/root/campaign/jobs/suministros-ramos/asset-manifest.json')


class SiteContract(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.company = json.loads(MANIFEST.read_text())
        cls.assets = json.loads(ASSET_MANIFEST.read_text())['assets']
        cls.html = (ROOT / 'index.html').read_text()
        cls.css = (ROOT / 'styles.css').read_text()
        cls.js = (ROOT / 'script.js').read_text()

    def test_required_files(self):
        for name in ('index.html', 'styles.css', 'script.js', 'image-sources.json', 'README.md', 'build-manifest.json'):
            self.assertTrue((ROOT / name).is_file(), name)

    def test_canonical_identity_and_contact(self):
        for value in (self.company['marker'], self.company['display_name'], self.company['address'], self.company['email']):
            self.assertIn(value, self.html)
        tel = ''.join(self.company['phone_href_segments'])
        self.assertIn(f'href="tel:{tel}"', html.unescape(self.html))
        self.assertIn(self.company['mailto'], self.html)

    def test_all_approved_assets_are_local_and_used(self):
        for asset in self.assets:
            self.assertTrue((ROOT / 'assets' / asset['file']).is_file(), asset['file'])
            self.assertIn(f'assets/{asset["file"]}', self.html)

    def test_no_lazy_loading_or_forbidden_features(self):
        self.assertNotRegex(self.html.lower(), r'loading\s*=\s*["\']lazy')
        forbidden = ('testimonio', '<video', 'chatgpt', 'catálogo de terceros')
        for term in forbidden:
            self.assertNotIn(term, self.html.lower())

    def test_accessible_mobile_navigation(self):
        self.assertRegex(self.html, r'aria-controls="[^\"]+"')
        self.assertIn('aria-expanded="false"', self.html)
        self.assertIn('addEventListener', self.js)


if __name__ == '__main__':
    unittest.main()
