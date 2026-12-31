// The lettering (src/fonts, licences in public/fonts-licence.txt). A browser only downloads a face when the page's
// theme or lettering uses it; the single file carries them all.
export const FONTS = [
  ['Inter', 'inter', '100 900'], ['Bricolage Grotesque', 'bricolage', '200 800'], ['Atkinson Hyperlegible', 'atkinson-400', '400'], ['Atkinson Hyperlegible', 'atkinson-700', '700'],
  ['Kalam', 'kalam', '700'], ['Schoolbell', 'schoolbell', '400'], ['Jersey 15', 'jersey', '400'], ['Bangers', 'bangers', '400'], ['Chakra Petch', 'chakra', '600'],
  ['JetBrains Mono', 'jetbrains', '100 800'], ['Outfit', 'outfit', '100 900'], ['Baloo 2', 'baloo', '400 800'], ['Fraunces', 'fraunces', '100 900'], ['Lora', 'lora', '400 700'],
  ['Playfair Display', 'playfair', '400 900'], ['Yatra One', 'yatra', '400']
];
const LATIN = 'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD';
// url(name): where the page finds the file.
export const fontsCss = url => FONTS.map(([family, file, weight]) => `@font-face{font-family:"${family}";font-weight:${weight};font-style:normal;font-display:swap;src:url(${url(file)}) format("woff2");unicode-range:${LATIN}}`).join('\n') + '\n';

// The text-size choice: every font size is multiplied by --ts. Letters inside drawings keep the size they were drawn for.
const DRAWN = /pu-(fig|fbd|ray|vec|shell|dot-|watchplot|axlabel|pt|err)|\bic-|katex|orbital/;
const NUM = /^(?:\d*\.?\d+px|clamp\([^;]*\))$/;
export const scaleText = css => css.replace(/([^{}]+)\{([^{}]*)\}/g, (all, sel, body) => DRAWN.test(sel) || /fill:/.test(body) || sel.includes('@font-face') ? all
  : `${sel}{${body.replace(/(^|;)(\s*font-size:\s*)([^;!]+)/g, (m, a, p, v) => NUM.test(v.trim()) ? `${a}${p}calc(${v.trim()}*var(--ts))` : m).replace(/(^|;)(\s*font:[^;]*?)(\d*\.?\d+px)(\/)/g, '$1$2calc($3*var(--ts))$4')}}`);

// A theme's rules are for the page, or for its small drawing in the picker (.tp-), which stands inside a page of another theme.
export const scoped = css => css.replace(/(^|[},{]\s*|,\s*)\[data-style="(\w+)"\](?= [^{\s])([^,{]*)/g, (m, a, id, rest) => `${a}${/\.tp-/.test(rest) ? '.tp-page' : 'html'}[data-style="${id}"]${rest}`);

// The theme's shapes: every corner is multiplied by --r (0 = square, 1 = as written) and every outline is --bw wide.
export const shape = css => css.replace(/([^{}]+)\{([^{}]*)\}/g, (all, sel, body) => /pu-(fig|fbd-(svg|obj)|watchplot)|katex|sr-only/.test(sel) ? all
  : `${sel}{${body.replace(/((?:^|;)\s*border(?:-[a-z]+)*-radius:)([^;!]+)/g, (m, p, v) => /calc|var|%/.test(v) ? m : p + v.replace(/(\d*\.?\d+)px/g, 'calc($1px*var(--r))'))
      .replace(/((?:^|;)\s*border:\s*)1(?:\.5)?px (solid|dashed) /g, '$1var(--bw) $2 ')}}`);
