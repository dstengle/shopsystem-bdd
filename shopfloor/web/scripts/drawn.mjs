/**
 * Runs the built app a page of the shop's server answers, in jsdom, and prints what it shows once no part of it is busy:
 * `npm run --silent drawn -- <address>` gives one JSON object, the `title`, the `headings`, the `links`, the
 * `paragraphs` and the `text` of its main region, and the `pieces` that text is written in. For the shop's Python
 * tests, which serve the page; jsdom runs no module script, so the text of each one the page names is run as a plain
 * one: the build is one file that imports nothing.
 */
import { JSDOM } from 'jsdom'

const WITHIN = 20_000
const address = process.argv[2]

async function text(url) {
  const answer = await fetch(url)
  if (!answer.ok) throw new Error(`${url} is answered ${answer.status}`)
  return answer.text()
}

const { window } = new JSDOM(await text(address), { url: address, runScripts: 'outside-only', pretendToBeVisual: true })
const { document } = window
window.fetch = (url) => fetch(new URL(url, address))     // jsdom has none; its AbortSignal is not Node's
for (const script of document.querySelectorAll('script[src]')) window.eval(await text(script.src))

const main = () => document.querySelector('main')
const until = Date.now() + WITHIN
while (main()?.getAttribute('aria-busy') !== 'false' || main().querySelector('[aria-busy="true"]')) {
  if (Date.now() > until) throw new Error(`${address} shows nothing after ${WITHIN} ms`)
  await new Promise((resolve) => setTimeout(resolve, 20))
}
const pieces = []     // each text the page writes, apart from the one beside it
const walk = document.createTreeWalker(main(), window.NodeFilter.SHOW_TEXT)
while (walk.nextNode()) pieces.push(walk.currentNode.textContent)
const shown = {
  pieces,
  title: document.title,
  headings: [...main().querySelectorAll('h1, h2, h3')].map((heading) => heading.textContent),
  links: [...main().querySelectorAll('a')].map((link) => link.getAttribute('href')),
  paragraphs: [...main().querySelectorAll('p')].map((paragraph) => paragraph.textContent),
  text: main().textContent,
}
process.stdout.write(JSON.stringify(shown), () => process.exit(0))
