import docx
from docx.document import Document as _Doc
from docx.oxml.table import CT_Tbl
from docx.oxml.text.paragraph import CT_P
from docx.table import Table
from docx.text.paragraph import Paragraph

path=r'D:\cbc\document\project\v2\design\ESDWAN-8224 共享CPE方案设计\天维共享CPE配置接口规范-通道 20261103-v1.0.docx'
doc=docx.Document(path)

def iter_block_items(parent):
    if isinstance(parent,_Doc):
        elm=parent.element.body
    else:
        elm=parent._tc
    for child in elm.iterchildren():
        if isinstance(child,CT_P):
            yield Paragraph(child,parent)
        elif isinstance(child,CT_Tbl):
            yield Table(child,parent)

out=[]
for blk in iter_block_items(doc):
    if isinstance(blk,Paragraph):
        t=blk.text.strip()
        if t:
            out.append(f"[{blk.style.name}] {t}")
    else:
        out.append('=== TABLE ===')
        for row in blk.rows:
            cells=[c.text.strip().replace('\n',' ') for c in row.cells]
            out.append(' | '.join(cells))
        out.append('=== END TABLE ===')

open(r'D:\cbc\hzw\_docx_dump.txt','w',encoding='utf-8').write('\n'.join(out))
print('lines',len(out))
