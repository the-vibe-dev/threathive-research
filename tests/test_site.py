import tempfile,unittest
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
from tools.build_site import build

class Links(HTMLParser):
    def __init__(self):super().__init__();self.links=[];self.ids=[];self.h1=0
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if tag=='h1':self.h1+=1
        if 'id' in attrs:self.ids.append(attrs['id'])
        for key in ('href','src'):
            if key in attrs:self.links.append(attrs[key])

class Site(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp=tempfile.TemporaryDirectory();cls.root=Path(cls.tmp.name);cls.result=build(cls.root);cls.parsed={}
        for f in cls.root.rglob('*.html'):
            parsed=Links();parsed.feed(f.read_text());cls.parsed[f]=parsed
    @classmethod
    def tearDownClass(cls):cls.tmp.cleanup()
    def test_page_inventory(self):
        self.assertEqual(self.result['html_pages'],23)
        self.assertTrue((self.root/'.nojekyll').is_file())
    def test_all_local_links_and_fragments_resolve(self):
        for f,p in self.parsed.items():
            for link in p.links:
                u=urlsplit(link)
                if u.scheme or u.netloc:continue
                if u.path:
                    self.assertTrue(u.path.startswith('/threathive-research/'),(f,link))
                    target=self.root/unquote(u.path.removeprefix('/threathive-research/'))
                    if target.is_dir():target=target/'index.html'
                else:target=f
                self.assertTrue(target.is_file(),(f,link))
                if u.fragment and target.suffix=='.html':self.assertIn(u.fragment,self.parsed[target].ids,(f,link))
    def test_single_title_and_unique_ids(self):
        for f,p in self.parsed.items():
            self.assertEqual(p.h1,1,f);self.assertEqual(len(set(p.ids)),len(p.ids),f)
    def test_publish_allowlist(self):
        for name in ('launch','site','tools','tests','.github','REVIEW.md','content-manifest.json'):
            self.assertFalse((self.root/name).exists(),name)
    def test_catalog_preserves_all_identities(self):
        html=(self.root/'samples/index.html').read_text()
        self.assertEqual(html.count('<tr data-item'),24)
        self.assertIn('CAPTURE HASH VERIFIED TRANSFER UNVERIFIED',html)
    def test_search_excludes_markdown_navigation(self):
        class Search(HTMLParser):
            values=[]
            def handle_starttag(self,tag,attrs):
                a=dict(attrs)
                if 'data-search-text' in a:self.values.append(a['data-search-text'])
        parser=Search();parser.values=[];parser.feed((self.root/'investigations/index.html').read_text())
        self.assertEqual(sum('php' in text for text in parser.values),1)
    def test_invalid_base_rejected(self):
        with self.assertRaises(ValueError):build(self.root,'../escape/')
    def test_page_prefix_is_configurable(self):
        with tempfile.TemporaryDirectory() as d:
            build(Path(d),'/preview/')
            html=(Path(d)/'index.html').read_text();self.assertIn('/preview/assets/site.css',html);self.assertNotIn('href="/threathive-research/',html)

if __name__=='__main__':unittest.main()
