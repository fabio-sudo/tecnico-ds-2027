// Confere se o <script> de uma página HTML compila. Uso: node checar_js.mjs caminho/index.html
import { readFileSync } from 'node:fs';

const html = readFileSync(process.argv[2], 'utf8');
const ini = html.lastIndexOf('<script>');
const fim = html.lastIndexOf('</script>');
const js = html.slice(ini + '<script>'.length, fim);
try {
  new Function(js);
  console.log('JS ok,', js.length, 'caracteres');
} catch (e) {
  console.log('JS com erro:', e.message);
  process.exit(1);
}
