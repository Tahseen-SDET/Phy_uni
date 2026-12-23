// Safe arithmetic evaluator for answer "check" expressions and learner input.
// Supports numbers (incl. 1.2e3), + - * / ^, parentheses, unary minus,
// constants pi, e, g (9.8, as NCERT uses), and functions sqrt, sin, cos, tan, asin, acos, atan (degrees),
// ln, log (base 10), exp, abs, min, max, round, floor. No eval(), no property access.

const FUNCS = {
  sqrt: Math.sqrt, abs: Math.abs, exp: Math.exp, ln: Math.log, log: Math.log10,
  sin: d => Math.sin(d * Math.PI / 180), cos: d => Math.cos(d * Math.PI / 180), tan: d => Math.tan(d * Math.PI / 180),
  asin: x => Math.asin(x) * 180 / Math.PI, acos: x => Math.acos(x) * 180 / Math.PI, atan: x => Math.atan(x) * 180 / Math.PI,
  min: Math.min, max: Math.max, round: Math.round, floor: Math.floor
};
const CONSTS = { pi: Math.PI, e: Math.E, g: 9.8 };

function tokenize(src) {
  const t = [];
  const s = String(src).replace(/×|·/g, '*').replace(/÷/g, '/').replace(/−/g, '-').replace(/π/g, 'pi').replace(/√/g, 'sqrt');
  let i = 0;
  while (i < s.length) {
    const c = s[i];
    if (/\s/.test(c)) { i++; continue; }
    const num = s.slice(i).match(/^(\d+\.?\d*|\.\d+)(e[+-]?\d+)?/i);
    if (num) { t.push({ k: 'n', v: parseFloat(num[0]) }); i += num[0].length; continue; }
    const id = s.slice(i).match(/^[a-z_][a-z0-9_]*/i);
    if (id) { t.push({ k: 'id', v: id[0] }); i += id[0].length; continue; }
    if ('+-*/^(),'.includes(c)) { t.push({ k: c }); i++; continue; }
    throw new Error('Unexpected character "' + c + '"');
  }
  return t;
}

export function evaluate(src, vars = {}) {
  const t = tokenize(src);
  let p = 0;
  const peek = () => t[p], eat = k => { if (!t[p] || t[p].k !== k) throw new Error('Expected ' + k); return t[p++]; };
  function expr() { let v = term(); while (peek() && (peek().k === '+' || peek().k === '-')) { const o = t[p++].k; const r = term(); v = o === '+' ? v + r : v - r; } return v; }
  function term() { let v = unary(); while (peek() && (peek().k === '*' || peek().k === '/')) { const o = t[p++].k; const r = unary(); v = o === '*' ? v * r : v / r; } return v; }
  function unary() { if (peek() && peek().k === '-') { p++; return -unary(); } if (peek() && peek().k === '+') { p++; return unary(); } return power(); }
  function power() { const b = atom(); if (peek() && peek().k === '^') { p++; return Math.pow(b, unary()); } return b; }
  function atom() {
    const tok = t[p++];
    if (!tok) throw new Error('Unexpected end');
    if (tok.k === 'n') return tok.v;
    if (tok.k === '(') { const v = expr(); eat(')'); return v; }
    if (tok.k === 'id') {
      const name = tok.v;
      if (peek() && peek().k === '(') {
        const f = FUNCS[name.toLowerCase()];
        if (!f) throw new Error('Unknown function ' + name);
        p++; const args = [expr()];
        while (peek() && peek().k === ',') { p++; args.push(expr()); }
        eat(')');
        return f(...args);
      }
      if (Object.prototype.hasOwnProperty.call(vars, name)) return Number(vars[name]);
      if (Object.prototype.hasOwnProperty.call(CONSTS, name)) return CONSTS[name];
      throw new Error('Unknown name ' + name);
    }
    throw new Error('Unexpected ' + tok.k);
  }
  const v = expr();
  if (p !== t.length) throw new Error('Unexpected input after expression');
  return v;
}

export function tryEvaluate(src, vars) { try { const v = evaluate(src, vars); return Number.isFinite(v) ? v : null; } catch (e) { return null; } }
