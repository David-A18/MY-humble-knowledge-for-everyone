#!/usr/bin/env node
// Parse Markdown documents for scripts/validate-repository-policy.py, with micromark: the CommonMark and
// GitHub-flavoured parser the website renders these pages with, so a link is judged the way it is shown.
// Reads a JSON array of documents on standard input and writes, for each, a JSON array of
// { kind: "link" | "image" | "html" | "text", line, value }, and for an inline image its description as alt (an image
// written by reference has no alt here: references are not accepted for images). It only parses; nothing in a document runs.
// Install what it needs with: npm ci --prefix scripts --ignore-scripts
import { fromMarkdown } from 'mdast-util-from-markdown';
import { gfmFromMarkdown } from 'mdast-util-gfm';
import { gfm } from 'micromark-extension-gfm';

const KINDS = { link: 'link', definition: 'link', image: 'image', imageReference: 'image', html: 'html', text: 'text' };

function read(markdown) {
  const found = [];
  const tree = fromMarkdown(markdown, { extensions: [gfm()], mdastExtensions: [gfmFromMarkdown()] });
  const pending = [[tree, 1]];
  while (pending.length) {
    const [node, parentLine] = pending.pop();
    const line = node.position?.start.line ?? parentLine; // bare addresses made into links carry no position
    const kind = KINDS[node.type];
    if (kind) found.push({ kind, line, value: node.url ?? node.value ?? '', ...(node.type === 'image' ? { alt: node.alt ?? '' } : {}) });
    for (let i = (node.children?.length ?? 0) - 1; i >= 0; i--) pending.push([node.children[i], line]);
  }
  return found;
}

const chunks = [];
for await (const chunk of process.stdin) chunks.push(chunk);
process.stdout.write(JSON.stringify(JSON.parse(Buffer.concat(chunks).toString('utf8')).map(read)));
