import {readFileSync} from 'node:fs';
import {mkdir} from 'node:fs/promises';
import path from 'node:path';
import MathJax from 'mathjax';
import sharp from 'sharp';

const mathjax = await MathJax.init({
  loader: {load: ['input/tex-base', '[tex]/ams', '[tex]/newcommand', '[tex]/textmacros', 'output/svg']},
  tex: {
    packages: ['base', 'ams', 'newcommand', 'textmacros'],
    formatError: (_jax, error) => { throw error; },
  },
  svg: {
    fontCache: 'none',
    displayOverflow: 'linebreak',
    linebreaks: {inline: false, width: '300px'},
  },
  startup: {typeset: false},
});
const adaptor = mathjax.startup.adaptor;
const output = process.argv[2];
const equations = JSON.parse(readFileSync(0, 'utf8'));
await mkdir(output, {recursive: true});
const sizes = {};

for (const {id, tex, display} of equations) {
  // Display layout wraps long equations; textstyle retains inline math sizing.
  const node = await mathjax.tex2svgPromise(display ? tex : `\\textstyle ${tex}`, {
    display: true,
    em: 16,
    ex: 8,
    containerWidth: 300,
  });
  const svg = adaptor.firstChild(node);
  const [, , viewWidth, viewHeight] = adaptor.getAttribute(svg, 'viewBox').split(/\s+/).map(Number);
  const width = Math.ceil(viewWidth * 16 / 1000);
  const height = Math.ceil(viewHeight * 16 / 1000);
  if (!Number.isFinite(width) || !Number.isFinite(height) || width > 300) {
    throw new Error(`Equation does not fit the 300px mobile layout: ${tex}`);
  }
  adaptor.setAttribute(svg, 'width', `${width}px`);
  adaptor.setAttribute(svg, 'height', `${height}px`);
  for (const [theme, ink] of Object.entries({light: '#707070', dark: '#c0c0c0'})) {
    adaptor.setAttribute(svg, 'color', ink);
    await sharp(Buffer.from(adaptor.serializeXML(svg)), {density: 216})
      .extend({top: 6, bottom: 6, left: 6, right: 6, background: 'transparent'})
      .png()
      .toFile(path.join(output, `${id}-${theme}.png`));
  }
  sizes[id] = {width: width + 4, height: height + 4};
}

console.log(JSON.stringify(sizes));
