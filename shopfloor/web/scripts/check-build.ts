/** Builds the app into a temporary folder and fails when the result is not what plugin/web/ holds. */
import { existsSync, mkdtempSync, readdirSync, readFileSync, rmSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join, relative } from 'node:path'
import { build } from 'vite'

const root = join(import.meta.dirname, '..')
const kept = join(root, '../plugin/web')

/** Each file below `folder`, by its path from there. */
function files(folder: string): Map<string, Buffer> {
  if (!existsSync(folder)) return new Map()
  const entries = readdirSync(folder, { recursive: true, withFileTypes: true }).filter((entry) => entry.isFile())
  return new Map(
    entries.map((entry) => {
      const path = join(entry.parentPath, entry.name)
      return [relative(folder, path), readFileSync(path)]
    }),
  )
}

const built = mkdtempSync(join(tmpdir(), 'shop-web-'))
try {
  await build({ root, logLevel: 'warn', build: { outDir: built, emptyOutDir: true } })
  const now = files(built)
  const before = files(kept)
  const differing = [...new Set([...now.keys(), ...before.keys()])].filter((path) => {
    const [a, b] = [now.get(path), before.get(path)]
    return !a || !b || !a.equals(b)
  })
  if (differing.length > 0) {
    console.error(`plugin/web/ is not the build of web/: ${differing.sort().join(', ')}`)
    console.error('Run `npm run build` in web/ and commit plugin/web/.')
    process.exitCode = 1
  }
} finally {
  rmSync(built, { recursive: true, force: true })
}
