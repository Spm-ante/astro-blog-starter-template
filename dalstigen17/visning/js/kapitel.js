// Visningens kapitel. Kamerorna är samma som i stillbilderna: plats, mål, brännvidd (mm), vertikal förskjutning.
const Z = 2.88;
export const KAPITEL = [
  { id: 'oversikt', flik: 'Översikt', rubrik: 'Dalstigen 17', text: 'Det låga huset står kvar. Fem och en halv meter söderut byggs ett nytt hus i två våningar, och mellan dem en uppvärmd vinterträdgård av glas. Tillsammans blir det ca 168 m² runt en gård med kvällssol.', vy: { p: [-17, 7, 13], m: [4.2, -3.6, 1.2], f: 32 }, dag: 'jun', tid: 17.5, start: true },
  { id: 'ankomsten', flik: 'Ankomsten', rubrik: 'Ankomsten', text: 'Du kommer hem till huset som det ser ut i dag, med tegeltak och ljus panel. På morgonen lyser solen på den mörkgröna dörren. Innanför finns bänk, krokar och hatthylla, och därefter köket.', vy: { p: [5.6, 12.4, .75], m: [4.5, 5.5], f: 26, s: .14 }, dag: 'jun', tid: 7.5 },
  { id: 'koket', flik: 'Köket', rubrik: 'Köket', text: 'Köksväggarna i det gamla huset tas bort och ger plats för ett kök på ca 17 m². Köksön är 2,2 × 1,0 meter med häll. Luckorna är salviagröna, bänkarna av ek och kaklet handgjort. En 2,7 meter bred öppning leder rakt ut i vinterträdgården.', vy: { p: [3.22, 2.30, 1.55], m: [8.73, 3.02], f: 21, s: -.02 }, dag: 'jun', tid: 14.25, gang: 1 },
  { id: 'vintertradgarden', flik: 'Vinterträdgården', rubrik: 'Vinterträdgården', text: 'Ett uppvärmt rum på ca 25 m² med isolerglas i tak och gavlar. Matbordet står mitt emellan husen. Golvet ligger på samma nivå i alla tre delarna av huset.', vy: { p: [5.35, -5.05, 1.55], m: [8.2, -.6], f: 20, s: .10 }, dag: 'jun', tid: 19, gang: 1 },
  { id: 'hallen', flik: 'Hallen', rubrik: 'Hallen i nya huset', text: 'Från vinterträdgården kliver du in på terrakottagolvet i den nya hallen. Bröstpanel och skåp under trappan är ockragula och ledstången röd. Bakom dörren längst in ligger tvätt och teknik.', vy: { p: [6.12, -9.5, 1.5], m: [8.55, -6.0], f: 20, s: .06 }, dag: 'jun', tid: 17.25, gang: 1 },
  { id: 'vardagsrummet', flik: 'Vardagsrummet', rubrik: 'Vardagsrummet', text: 'Ca 30 m² med brädgolv och 2,5 meter i tak. Glasdörrar vetter mot gården i väster och fönster mot söder. Det nya huset får sin egen lugna del när köket och matplatsen ligger på andra sidan vinterträdgården.', vy: { p: [5.75, -6.35, 1.5], m: [1.9, -11.2], f: 21, s: -.03 }, dag: 'jun', tid: 18.75, gang: 1 },
  { id: 'sovrummet', flik: 'Sovrummet', rubrik: 'Föräldrasovrummet', text: 'Ca 12 m² på övervåningen, öppet ända upp till nock. Fönster åt söder och väster, bröstpanel i dämpat rosa och läslampor av mässing.', vy: { p: [4.55, -9.66, Z + 1.5], m: [1.45, -11.35], f: 21, s: .02 }, dag: 'jun', tid: 16.5, gang: 1 },
  { id: 'barnrummen', flik: 'Barnrummen', rubrik: 'Barnrummen', text: 'Två rum på ca 8 och 9 m², med var sitt fönster och egen dörr. Det ena får ett sovhems ovanför sängen eftersom taket är öppet till nock.', vy: { p: [5.35, -8.22, Z + 1.5], m: [4.55, -5.9], f: 19 }, dag: 'jun', tid: 19, gang: 1, vaxla: [['Barnrum 2', { p: [5.35, -8.22, Z + 1.5], m: [4.55, -5.9], f: 19 }, 'barnrum-2'], ['Barnrum 1', { p: [3.05, -5.95, Z + 1.55], m: [1.75, -9.0], f: 14, s: .05 }, 'barnrum-1']] },
  { id: 'duschen', flik: 'Duschen', rubrik: 'Duschrummet', text: 'Ca 5 m² på övervåningen med grönt handgjort kakel och mosaikgolv. Fönstret ger morgonsol.', vy: { p: [6.05, -10.62, Z + 1.5], m: [8.9, -11.6], f: 18, s: -.02 }, dag: 'jun', tid: 9.25, gang: 1 },
  { id: 'kvallen', flik: 'Kvällen', rubrik: 'Kvällen på gården', text: 'Gården ligger i lä mellan husen och öppnar sig mot väster. Vid midsommar når solen större delen av gården från halv fem till halv tio på kvällen, så länge träden i väster hålls låga.', vy: { p: [-1.9, -3.9, 1.45], m: [6.0, -1.9], f: 20, s: .10 }, dag: 'jun', tid: 22, fran: 20.5 },
  { id: 'solen', flik: 'Solen', rubrik: 'Solen över året', panel: 'solen', docka: { v: 'G', yaw: 124, pitch: 33, dist: 43, cz: 3.4 }, dag: 'jun', tid: 13 },
  { id: 'planen', flik: 'Planen', rubrik: 'Planer och mått', panel: 'planen', docka: { v: 'g', yaw: -90, pitch: 89, dist: 38, cy: -2.3 }, dag: 'jun', tid: 13 },
  { id: 'farger', flik: 'Färger', rubrik: 'Prova färgerna', panel: 'farger', vy: { p: [-1.9, -3.9, 1.45], m: [6.0, -1.9], f: 20, s: .10 }, dag: 'jun', tid: 18 },
  { id: 'nasta-steg', flik: 'Nästa steg', rubrik: 'Siffror och nästa steg', panel: 'nasta', vy: { p: [-16.0, -5.5, 2.6], m: [4.0, -3.2], f: 30, s: .06 }, dag: 'sep', tid: 17 },
];
// exponering uppmätt i stillbilderna: zon -> (solriktning, solhöjd, steg)
export const EXP = { kok: [258, 26, -.65], gamla: [258, 26, -.3], vinter: [265, 30, -2.5], vardag: [258, 26, -.7], hall: [262, 30, -.45], tvatt: [262, 30, .1], sovrum: [245, 26, -.55], barn1: [285, 20, -.2], barn2: [290, 20, .95], uhall: [262, 30, .1], dusch: [110, 25, .85], ute: [285, 14, -3.6] };
export const RUM = {
  g: [['Kök', 'ca 17 m²', 7.0, 2.6], ['Entré', '', 4.4, 4.6], ['Sovrum', 'befintligt', 1.3, 4.0], ['Vinterträdgård', 'ca 25 m²', 6.0, -2.9], ['Gård', 'ca 29 m²', .4, -3.0], ['Vardagsrum', 'ca 30 m²', 3.4, -9.2], ['Hall', '', 7.2, -8.4], ['Tvätt och teknik', 'ca 7 m²', 7.6, -11.0]],
  u: [['Sovrum', 'ca 12 m²', 3.4, -10.8], ['Barnrum 1', 'ca 8 m²', 2.2, -7.4], ['Barnrum 2', 'ca 9 m²', 5.2, -7.0], ['Dusch', 'ca 5 m²', 7.6, -11.3], ['Hall', 'ca 7 m²', 6.6, -9.4]],
};
export const MATT = {
  g: [['8,9 m', [0, 7.6], [8.9, 7.6]], ['5,5 m', [10.3, 0], [10.3, 5.5]], ['5,5 m', [10.3, -5.5], [10.3, 0]], ['6,8 m', [10.3, -12.3], [10.3, -5.5]], ['8,6 m', [.8, -13.3], [9.4, -13.3]]],
  u: [['6,8 m', [10.3, -12.3], [10.3, -5.5]], ['8,6 m', [.8, -13.3], [9.4, -13.3]]],
};
export const FARGER = [
  { id: 'fasad', kort: 'fasaden', namn: 'Fasad, nya huset', mat: ['ochre'], val: [['Ockra', '#D3A763'], ['Järnvitriol', '#A9A79C'], ['Faluröd', '#8C3B2C'], ['Ljusgrå', '#D3CCBC']], kap: 'farger' },
  { id: 'kok', kort: 'köksluckorna', namn: 'Köksluckor och kökspanel', mat: ['sage', 'sage_parl'], val: [['Salvia', '#A3B095'], ['Ockra', '#D2AC66'], ['Blågrå', '#8FA0A6'], ['Linoljevit', '#E9E4D6']], kap: 'koket' },
  { id: 'hall', kort: 'hallpanelen', namn: 'Panel i nya hallen', mat: ['ochreint', 'ochreint_parl'], val: [['Ockra', '#D2AC66'], ['Salvia', '#A3B095'], ['Dämpat rosa', '#D3A794'], ['Linoljevit', '#E9E4D6']], kap: 'hallen' },
];
