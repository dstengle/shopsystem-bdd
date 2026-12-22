import react from '@vitejs/plugin-react'
import { defineConfig } from 'vitest/config'

export default defineConfig({
  plugins: [react()],
  // the built app is kept in the plugin, so a user of the plugin needs no Node
  // with the licence of each package whose code is in it, named by the plugin's THIRD_PARTY_NOTICES.md
  build: { outDir: '../plugin/web', emptyOutDir: true, license: { fileName: 'licenses.md' } },
  test: { environment: 'jsdom', setupFiles: './src/setupTests.ts' },
})
