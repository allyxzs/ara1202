import json,os,re,sys,unittest
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from painel_vendas.core import DEMO,panel,grafico_svg
from painel_vendas.web import PAGINA
ROOT=os.path.join(os.path.dirname(__file__),"..")
class T(unittest.TestCase):
    def test_demo(self):
        d=panel(DEMO); self.assertEqual(d["team"]["attainmentPct"],73.54)
        self.assertEqual(d["sellers"][0]["name"],"Ana"); self.assertEqual(d["sellers"][0]["attainmentPct"],92.0)
        self.assertEqual(d["sellers"][-1]["neededPerDay"],1633.33)
    def test_status_and_validation(self):
        d=panel({"day":30,"daysInPeriod":30,"sellers":[{"name":"X","target":100,"sold":120,"deals":2}]})
        self.assertEqual(d["sellers"][0]["status"],"achieved")
        with self.assertRaises(ValueError): panel({"day":31,"daysInPeriod":30,"sellers":[{"name":"X","target":1,"sold":0}]})
    def test_grafico(self): self.assertEqual(grafico_svg(),grafico_svg()); self.assertIn("ARA 1202",grafico_svg())
    def test_trilingual(self):
        i18n=json.loads(re.search(r"const I18N = (\{.*?\});\nlet lang",PAGINA,re.S).group(1))
        self.assertEqual(sorted(i18n["en"]),sorted(i18n["pt"])); self.assertEqual(sorted(i18n["en"]),sorted(i18n["es"]))
        self.assertIn('data-lang="es"',PAGINA); self.assertIn('localStorage.getItem("ara1202-lang") || "en"',PAGINA)
    def test_readmes(self):
        en=open(os.path.join(ROOT,"README.md")).read()
        self.assertIn("README.pt-BR.md",en); self.assertIn("README.es.md",en); self.assertIn("assets/demo.gif",en)
        self.assertIn("README.md",open(os.path.join(ROOT,"README.pt-BR.md")).read())
        self.assertIn("README.md",open(os.path.join(ROOT,"README.es.md")).read())
if __name__=="__main__": unittest.main()
