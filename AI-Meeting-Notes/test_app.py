from unittest.mock import patch,MagicMock
from pathlib import Path
import app,json,unittest
class Test(unittest.TestCase):
 def test_export(self):
    text='Noé teste vendredi'
    arg=(text,'Résumé',[['Action','Tester','Noé','vendredi',text]])
    with self.assertRaises(app.gr.Error):app.export(*arg,False)
    pdf,csv,js=map(Path,app.export(*arg,True))
    assert pdf.read_bytes().startswith(b'%PDF')
    assert 'Tester' in csv.read_text(encoding='utf8')
    assert json.loads(js.read_text(encoding='utf8'))['elements'][0]['responsable']=='Noé'
 def test_model(self):
    with patch('app.client') as c:
        c.return_value.responses.parse.return_value.output_parsed=app.Report(resume='Essai',elements=[app.Item(type='Action',texte='Relancer',responsable='Noé',echeance='lundi',citation='On doit relancer')])
        assert app.analyze('On doit relancer',True)[1][0][2:4]==['','']
 def test_consent(self):
    with self.assertRaises(app.gr.Error):app.client(False)
if __name__=='__main__':unittest.main()
