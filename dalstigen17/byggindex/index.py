# Build index for Dalstigen 17: quantity x (hours x hourly price + material) + fixed sums. All prices incl. VAT, before the ROT deduction.
import json, math
R = dict(sn=(640,720,850), pl=(690,760,865), ro=(800,900,1050), el=(600,750,900), ma=(600,700,800), gm=(1200,1500,1900), an=(600,700,850))
YRKE = dict(sn='Snickare', pl='Plattsättare', ro='Rörmokare', el='Elektriker', ma='Målare', gm='Grävmaskin med förare', an='Markarbetare')
V='https://www.vaxholm.se/download/18.'
SRC = {
 'taxa': ('Vaxholms taxa 2026', V+'2ddd516d19d2177b824386b/1774431805972/SBN%20Taxor%20och%20avgifter%202026%20%C2%A73_KF%202026-02-16.pdf'),
 'dp': ('Detaljplan 377, planbeskrivning', V+'62f7e1a4172a22fbd361043/1591951255777/Dp377_Planbeskrivning.pdf'),
 'karta': ('Detaljplan 377, plankarta med höjdkurvor', V+'62f7e1a4172a22fbd361044/1591951255990/Dp377_Plankarta.pdf'),
 'lm': ('Lantmäteriet, höjdmodell och fastighetsgräns i Min karta', 'https://minkarta.lantmateriet.se/'),
 'sgu': ('SGU, jorddjupsmodell', 'https://apps.sgu.se/kartvisare/kartvisare-jorddjup.html'),
 'raa': ('Riksantikvarieämbetets lämningar i Min karta', 'https://minkarta.lantmateriet.se/'),
 'takm': ('Offerta, takmaterial', 'https://offerta.se/guider/bygg-och-renovering/guide-till-takmaterial'),
 'till': ('Offerta, om- och tillbyggnad', 'https://offerta.se/guider/bygg-och-renovering/vad-kostar-om-och-tillbyggnation'),
 'scb': ('SCB, priser för nyproducerade bostäder 2025', 'https://www.scb.se/hitta-statistik/statistik-efter-amne/boende-bebyggelse-och-mark/byggande-och-ombyggnad/priser-for-nyproducerade-bostader/pong/statistiknyhet/priser-for-nyproducerade-bostader-2025/'),
 'bki': ('SCB, byggkostnadsindex november 2026', 'https://www.scb.se/hitta-statistik/statistik-efter-amne/priser-och-ekonomiska-tendenser/priser/byggkostnadsindex-bki/pong/statistiknyhet/byggkostnadsindex-for-byggnader-november-2026/'),
 'rot': ('Skatteverket, belopp 2026', 'https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba89.html'),
 'gen': ('Detaljplan 377, genomförandebeskrivning', V+'62f7e1a4172a22fbd361042/1591951255610/Dp377_Genomfbeskrivning.pdf'),
 'snick': ('Byggahus, timpris snickare 2026', 'https://www.byggahus.se/timpris-snickare-vad-kostar-en-snickare-2026'),
 'platt': ('Byggahus, timpris plattsättare 2026', 'https://www.byggahus.se/plattsattare-har-blivit-14-procent-dyrare-se-timpriser-i-13-stader'),
 'ror': ('Byggahus, timpris rörmokare', 'https://www.byggahus.se/rormokare-pris-timpris'),
 'elt': ('Expert-Zoom, elektriker i Stockholm 2026', 'https://expert-zoom.com/se/tidskrift/bygg-renovering/elektriker-pris'),
 'malt': ('Byggahus, hantverkarpriser 2025', 'https://byggahus.se/priser-pa-snickare-malare-elektriker-rormokare'),
 'grav': ('Byggahus forum, timpris grävmaskin', 'https://www.byggahus.se/forum/threads/timpris-leja-gravmaskin.424178/'),
 'grund': ('Offerta, grundgjutning', 'https://offerta.se/guider/tomt-och-markarbeten/vad-kostar-en-grundgjutning'),
 'berg': ('Byggahus forum, sprängning', 'https://www.byggahus.se/forum/threads/vad-gav-du-for-sprangningen.62933/'),
 'mur': ('Byggahus forum, stödmur', 'https://www.byggahus.se/forum/threads/tips-pa-stodmur-kostnad-tack.87482/'),
 'dran': ('Bygghemma, dränering', 'https://www.bygghemma.se/reportage-och-guider/dranering-kostnad/'),
 'konstr': ('Offerta, konstruktionsritningar', 'https://offerta.se/guider/arkitekt-och-inredning/vad-kostar-konstruktionsritningar'),
 'rit': ('Byggahus forum, bygglovsritningar', 'https://www.byggahus.se/forum/threads/kostnad-for-bygglovs-och-konstruktionsritningar-tillbyggnad.421859/'),
 'panel': ('Hornbach, ytterpanel 22x145', 'https://www.hornbach.se/p/ytterpanel-grundmalad-22x145x4200-mm/8343222/'),
 'regel': ('Hornbach, regel 45x195 C24', 'https://www.hornbach.se/p/regel-45x195x4200-mm-c24/5116806/'),
 'fonster': ('Bygghemma, vad fönster kostar', 'https://www.bygghemma.se/reportage-och-guider/vad-kostar-det-att-byta-fonster/'),
 'tegel': ('Sambla, byta tak', 'https://www.sambla.se/bolan/renovering/byta-tak-kostnad/'),
 'golv': ('Bygghemma, massivt furugolv', 'https://www.bygghemma.se/golv-och-vagg/golv/tragolv/massivt-tragolv/massivt-tragolv-dalafloda-hardpine-economy-dolomit/p-452826-449411'),
 'golv2': ('Hornbach, massivt furugolv 25 mm', 'https://www.hornbach.se/p/massivt-tragolv-dalafloda-hardpine-sober-borstat-25x183mm/6468750/'),
 'terra': ('Hornbach, klinker terrakotta', 'https://www.hornbach.se/p/klinker-rustic-terracotta-matt-33x33cm/5612633/'),
 'trappa': ('Offerta, trappor', 'https://offerta.se/guider/bygg-och-renovering/vad-kostar-trappor'),
 'bad': ('Boio, badrum 2026', 'https://boio.se/guide/badrumsrenovering-pris-2026'),
 'elm2': ('Byggahus forum, el per m²', 'https://www.byggahus.se/forum/threads/kostnad-tillval-el.369351/'),
 'gv': ('Offerta, golvvärme', 'https://offerta.se/bygg-och-renovering/golvvarme/vad-kostar-det-att-lagga-in-golvvarme'),
 'vp': ('Boio, värmepump 2026', 'https://boio.se/guide/varmepump-villa-2026'),
 'ftx': ('Byggahus forum, FTX-offerter', 'https://www.byggahus.se/forum/threads/pris-ftx-ventilation.247131/'),
 'orang': ('Bygghemma, orangeri 25 m²', 'https://www.bygghemma.se/tradgard-och-utemiljo/uterum/kompletta-uterum-och-inglasat-uterum/fristaende-uterum/vaxthus-och-orangeri-landskap-gronska-vinter-25-kvm/p-1342458'),
 'uterum': ('Hornbach, uterum 24 m² året runt', 'https://www.hornbach.se/p/uterum-halle-haverdal-fristaende-vinter-24/4669978/'),
 'skjut': ('Hornbach, skjutparti 2,71 m', 'https://www.hornbach.se/p/skjutdorrsparti-halle-primolux-isoler-vit-3st-106x2710x1990mm/12723881/'),
 'skjut2': ('Bygghemma, skjutdörr i trä', 'https://www.bygghemma.se/tradgard-och-utemiljo/uterum/fasadparti/skjutpartier/skjutdorr-traryd-fonster-c-tra/p-645842'),
 'kok': ('Offerta, nytt kök', 'https://offerta.se/bygg-och-renovering/koksrenovering/vad-kostar-det-att-renovera-koket'),
 'kok2': ('Boio, kök 2026', 'https://boio.se/guide/kokrenovering-2026-pris'),
 'kyl': ('Elgiganten, integrerat kylskåp', 'https://www.elgiganten.se/product/vitvaror/kyl-frys/kylskap/epoq-kylskap-etr177i24d-integrerat/780160'),
 'kakel': ('Hornbach, zellige grön', 'https://www.hornbach.se/p/kakel-zellige-green-gron-blank-12x12x0-85cm/12347116/'),
 'farg': ('Sambla, måla om huset', 'https://www.sambla.se/bolan/renovering/mala-om-huset-kostnad/'),
 'stallning': ('Byggahus forum, ställning', 'https://www.byggahus.se/forum/threads/byggstallning-hyrpris.101099/'),
}
GR = [('A','Handlingar, lov och kontroll'),('B','Mark och grund'),('C','Nya huset ovanför grunden'),('D','Vinterträdgården ovanför grunden'),('E','Förhallen'),('F','Ombyggnaden av lilla huset'),('G','Snickerier och belysning'),('H','Gård och trädgård'),('I','Byggplatsen')]
X = []
def T(id, namn, qty, enh, hur, arb=(), mat=(0,0,0), fast=(0,0,0), kx=2, varfor='', pris='C', kalla=(), prio='grund', not_='', steg=0, arbandel=None):
    """arb: [(trade, (low, likely, high) hours per unit)], mat: kr per unit, fast: fixed kr; pris A = tariff, B = shop price or price guide, C = my assessment"""
    c = []
    for i in range(3): c.append(qty * (sum(h[i] * R[y][i] for y, h in arb) + mat[i]) + fast[i])
    lab = qty * sum(h[1] * R[y][1] for y, h in arb) + (arbandel or 0) * fast[1]; tim = {y: round(qty * h[1], 1) for y, h in arb}
    X.append(dict(id=id, g=id[0], namn=namn, qty=qty, enh=enh, hur=hur, lo=round(c[0]), li=round(c[1]), hi=round(c[2]), arb=round(lab), tim=tim, kx=kx, varfor=varfor, pris=pris, kalla=list(kalla), prio=prio, nt=not_, steg=steg,
      per=[round(sum(h[i]*R[y][i] for y,h in arb)+mat[i]) for i in range(3)] if qty and (arb or any(mat)) else None, mat=mat[1], timenh=round(sum(h[1] for _,h in arb),2)))

# pages I have opened and read myself; the rest are figures from search extracts, not checked on the page
LAST='taxa dp karta gen lm sgu raa grund trappa bad kok kok2 vp gv dran konstr orang fonster takm till scb bki golv skjut2'.split()
