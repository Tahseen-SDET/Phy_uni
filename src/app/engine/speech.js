// Turn pack text (with $TeX$ and unit symbols) into words a speech voice reads naturally. Pure functions.

const CMD = {
  times: ' times ', cdot: ' times ', div: ' divided by ', approx: ' approximately ', propto: ' is proportional to ',
  Delta: ' change in ', delta: ' small change in ', theta: ' theta ', rho: ' rho ', lambda: ' lambda ', pi: ' pi ',
  omega: ' omega ', alpha: ' alpha ', beta: ' beta ', mu: ' mu ', sigma: ' sigma ', phi: ' phi ', eta: ' eta ', gamma: ' gamma ',
  sin: ' sine ', cos: ' cos ', tan: ' tan ', log: ' log ', ln: ' natural log ',
  le: ' is at most ', leq: ' is at most ', ge: ' is at least ', geq: ' is at least ', ne: ' is not equal to ', neq: ' is not equal to ',
  lt: ' is less than ', gt: ' is greater than ', to: ' to ', rightarrow: ' gives ', Rightarrow: ' so ', implies: ' so ',
  circ: ' degrees', infty: ' infinity ', pm: ' plus or minus ', degree: ' degrees',
  left: '', right: '', quad: ' ', qquad: ' ', displaystyle: '', textstyle: '', mathrm: '', text: '', mathbf: '', vec: ''
};

export function texToWords(src) {
  let s = String(src);
  s = s.replace(/\\(?:text|mathrm|mathbf|operatorname)\{([^{}]*)\}/g, ' $1 ');
  s = s.replace(/\\vec\{([^{}]*)\}/g, ' vector $1 ');
  for (let i = 0; i < 4; i++) s = s.replace(/\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}/g, ' $1 over $2 ');
  s = s.replace(/\\[dt]?frac\s*([0-9a-zA-Z])([0-9a-zA-Z])/g, ' $1 over $2 ');
  for (let i = 0; i < 4; i++) s = s.replace(/\\sqrt\{([^{}]*)\}/g, ' the square root of $1 ');
  s = s.replace(/\^\{?\\circ\}?/g, ' degrees');
  s = s.replace(/\^\{2\}|\^2(?![0-9])/g, ' squared ').replace(/\^\{3\}|\^3(?![0-9])/g, ' cubed ');
  s = s.replace(/\^\{([^{}]*)\}/g, ' to the power $1 ').replace(/\^(-?\w)/g, ' to the power $1 ');
  s = s.replace(/_\{([^{}]*)\}/g, ' $1 ').replace(/_(\w)/g, ' $1 ');
  s = s.replace(/\\[,;: !]/g, ' ').replace(/\\%/g, ' percent');
  s = s.replace(/\\([a-zA-Z]+)/g, (m, name) => (name in CMD ? CMD[name] : ' ' + name + ' '));
  s = s.replace(/[{}]/g, ' ');
  s = s.replace(/=/g, ' equals ').replace(/\+/g, ' plus ').replace(/\s[−-]\s/g, ' minus ').replace(/^[−-]|([(\s])[−-](?=\w)/g, '$1minus ');
  s = s.replace(/\//g, ' over ').replace(/×/g, ' times ').replace(/≈/g, ' approximately ');
  return s.replace(/\s+/g, ' ').trim();
}

// Units after a number, longest first.
const UNITS = [
  ['m/s²', 'metres per second squared'], ['m/s^2', 'metres per second squared'], ['km/h', 'kilometres per hour'], ['m/s', 'metres per second'],
  ['J/(kg °C)', 'joules per kilogram per degree Celsius'], ['J/(g °C)', 'joules per gram per degree Celsius'], ['kPa cm³', 'kilopascal cubic centimetres'], ['W/m²', 'watts per square metre'], ['J/g', 'joules per gram'],
  ['g/cm³', 'grams per cubic centimetre'], ['kg/m³', 'kilograms per cubic metre'], ['J/kg', 'joules per kilogram'], ['N/kg', 'newtons per kilogram'],
  ['N/cm²', 'newtons per square centimetre'], ['N/m²', 'newtons per square metre'], ['Pa/m', 'pascals per metre'], ['g/cm', 'grams per centimetre'],
  ['kPa', 'kilopascals'], ['hPa', 'hectopascals'], ['MPa', 'megapascals'], ['Pa', 'pascals'], ['cm³', 'cubic centimetres'], ['cm²', 'square centimetres'], ['mm²', 'square millimetres'],
  ['°C', 'degrees Celsius'], ['°F', 'degrees Fahrenheit'], ['°', 'degrees'], ['Ω', 'ohms'], ['kWh', 'kilowatt hours'], ['MWh', 'megawatt hours'], ['GWh', 'gigawatt hours'], ['TWh', 'terawatt hours'], ['kJ', 'kilojoules'], ['MJ', 'megajoules'], ['kW', 'kilowatts'],
  ['kg', 'kilograms'], ['km', 'kilometres'], ['cm', 'centimetres'], ['mm', 'millimetres'], ['Hz', 'hertz'], ['ms', 'milliseconds'],
  ['mm³', 'cubic millimetres'], ['ppm', 'parts per million'], ['cal', 'calories'], ['K', 'kelvins'], ['m²', 'square metres'], ['m³', 'cubic metres'], ['nC', 'nanocoulombs'], ['N', 'newtons'], ['J', 'joules'], ['W', 'watts'], ['V', 'volts'],
  ['A', 'amps'], ['s', 'seconds'], ['m', 'metres'], ['g', 'grams'], ['h', 'hours'], ['%', 'percent']
];
const escRe = t => t.replace(/[.*+?^${}()|[\]\\/]/g, '\\$&');
const UNIT_RE = new RegExp('(\\d)\\s?(' + UNITS.map(u => escRe(u[0])).join('|') + ')(?![A-Za-z0-9²³])', 'g');
const UNIT_WORD = Object.fromEntries(UNITS);
// "1 newton", "1 metre per second", "1 degree Celsius": only the unit's first word loses its plural.
const singular = w => w === 'hertz' ? w : w === 'kilowatt hours' ? 'kilowatt hour' : w.replace(/^((?:cubic|square) )?(\w+?)s\b/, '$1$2');

// Plain sentence for speaking: TeX in $…$ read as words, **bold** and *italic* marks dropped, units spelled out.
export function speakable(text) {
  let s = String(text || '');
  s = s.replace(/\$\$([\s\S]+?)\$\$|\$([^$\n]+?)\$/g, (m, a, b) => ' ' + texToWords(a !== undefined ? a : b) + ' ');
  s = s.replace(/\*\*(.+?)\*\*/g, '$1').replace(/(^|[^*])\*([^*\n]+?)\*/g, '$1$2');
  s = s.replace(/(^|[^\d.,])(\d{1,3}(?: \d{3})+)(?![\d.,]*\d)/g, (m, a, n) => a + n.replace(/ /g, ''));   // 101 000 is one number
  s = s.replace(UNIT_RE, (m, d, u, off, all) => {
    const word = UNIT_WORD[u];
    const one = d === '1' && !/[\d.,]$/.test(all.slice(0, off));
    return d + ' ' + (one ? singular(word) : word);
  });
  s = s.replace(/(\d)\s?–\s?(\d)/g, '$1 to $2').replace(/→/g, ' gives ');
  return s.replace(/\s+([.,;:!?])/g, '$1').replace(/\s+/g, ' ').trim();
}
