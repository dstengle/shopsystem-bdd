import react from '@vitejs/plugin-react'
import { defineConfig } from 'vitest/config'

export default defineConfig({
  plugins: [react()],
  // the built app is kept in the plugin, so a user of the plugin needs no Node
  build: { outDir: '../plugin/web', emptyOutDir: true },
  test: { environment: 'jsdom', setupFiles: './src/setupTests.ts' },
})
