from pathlib import Path
import xml.etree.ElementTree as ET,json,zipfile,re
root=Path(__file__).resolve().parents[1]; ns={'a':'http://schemas.microsoft.com/analysisservices/2003/engine'}
files=[p for p in root.iterdir() if p.suffix in {'.cube','.ds','.dsv','.dim','.partitions','.dwproj','.database'}]
for p in files: ET.parse(p)
cube=ET.parse(root/'Adventure Works DW2019.cube').getroot()
groups=[n.text for n in cube.findall('./a:MeasureGroups/a:MeasureGroup/a:Name',ns)]
mdx='\n'.join(n.text or '' for n in cube.findall('.//a:Text',ns))
members=re.findall(r'CREATE MEMBER CURRENTCUBE\.\[Measures\]\.\[([^]]+)\]',mdx)
assert len(groups)==2 and len(members)==7
print(f'PASS: {len(files)} XML project/model files parse.')
print('Measure groups:',json.dumps(groups));print('Calculated members:',json.dumps(members))
with zipfile.ZipFile(root/'Business Intelligence Systems Assignment.pbix') as z:
    assert z.testzip() is None
    layout=json.loads(z.read('Report/Layout').decode('utf-16-le'))
    pages=[{'name':s.get('displayName'),'visuals':len(s.get('visualContainers',[]))} for s in layout['sections']]
    assert len(pages)==2
    print('PBIX saved layout:',json.dumps(pages))
print('NOT RUN: SQL Server/SSAS deployment, cube processing, Power BI refresh or MDX result queries.')
print('Sample-database values are not real company performance or market share.')

# Preserve the exact existing dashboard image rather than fabricating a refreshed view.
with zipfile.ZipFile(root/'BIS Report - Faiyad Mahabub.docx') as z:
    raw=z.read('word/media/image35.png')
assets=root/'docs/assets'; assets.mkdir(exist_ok=True)
(assets/'historical-profitability.png').write_bytes(raw)
print('Extracted historical dashboard screenshot: original report word/media/image35.png; no refresh.')
