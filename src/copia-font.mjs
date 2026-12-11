// Copia in ../fonts i 4 file di carattere usati dal sito (Inter e Space Grotesk, latin + latin-ext)
import { copyFileSync, mkdirSync } from 'node:fs';
const out = new URL('../fonts/', import.meta.url);
mkdirSync(out, { recursive: true });
const files = [
  ['@fontsource-variable/inter', 'inter-latin-wght-normal.woff2'],
  ['@fontsource-variable/inter', 'inter-latin-ext-wght-normal.woff2'],
  ['@fontsource-variable/space-grotesk', 'space-grotesk-latin-wght-normal.woff2'],
  ['@fontsource-variable/space-grotesk', 'space-grotesk-latin-ext-wght-normal.woff2'],
];
for (const [pkg, f] of files) {
  copyFileSync(new URL(`./node_modules/${pkg}/files/${f}`, import.meta.url), new URL(f, out));
  console.log('copiato fonts/' + f);
}
