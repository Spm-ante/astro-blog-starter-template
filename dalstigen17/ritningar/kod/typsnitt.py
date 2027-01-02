# Inter (OTF, cubic) -> TTF (quadratic) so that reportlab can embed it
from fontTools.ttLib import TTFont, newTable
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools import subset
import sys
KEEP=''.join(map(chr,list(range(32,127))+list(range(160,256))))+'–—’”“…•·×≤≥≈±²³°→←↑↓↔½¼¾⌀Øøµ√−✓≠▼▲◆'
for n in ('Regular','Medium','SemiBold','Bold','Italic'):
    f=TTFont(f'/usr/share/fonts/opentype/inter/Inter-{n}.otf'); o=subset.Options(); o.layout_features=[]; o.name_IDs=['*']; o.notdef_outline=True; o.drop_tables+=['GSUB','GPOS','GDEF']; s=subset.Subsetter(o)
    # tabular figures as the ordinary digits
    s.populate(text=KEEP); s.subset(f); gs=f.getGlyphSet(); gl={}
    for g in f.getGlyphOrder(): p=TTGlyphPen(gs); gs[g].draw(Cu2QuPen(p,1.0,reverse_direction=True)); gl[g]=p.glyph()
    f['loca']=newTable('loca'); t=f['glyf']=newTable('glyf'); t.glyphOrder=f.getGlyphOrder(); t.glyphs=gl; del f['CFF ']
    if 'VORG' in f: del f['VORG']
    for g in gl: gl[g].recalcBounds(t); a,_=f['hmtx'][g]; f['hmtx'][g]=(a,getattr(gl[g],'xMin',0) or 0)
    m=f['maxp']; m.tableVersion=0x00010000
    for k,v in dict(maxZones=1,maxTwilightPoints=0,maxStorage=0,maxFunctionDefs=0,maxInstructionDefs=0,maxStackElements=0,maxSizeOfInstructions=0,maxComponentElements=0).items(): setattr(m,k,v)
    f['post'].formatType=2.0; f['post'].extraNames=[]; f['post'].mapping={}; f['post'].glyphOrder=f.getGlyphOrder(); f.sfntVersion='\x00\x01\x00\x00'; f.save(f'typ/{n}.ttf'); print(n,len(gl))
