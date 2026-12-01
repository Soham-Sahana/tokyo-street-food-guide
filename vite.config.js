import { resolve } from 'path';
import { defineConfig } from 'vite';

export default defineConfig({
  base: './',
  build: {
    outDir: 'dist',
    emptyOutDir: true,
    rollupOptions: {
      input: {
        main: resolve(__dirname, 'index.html'),
        top10: resolve(__dirname, 'top10.html'),
        saved: resolve(__dirname, 'saved.html'),
        notes: resolve(__dirname, 'notes.html'),
        detail: resolve(__dirname, 'detail.html')
      }
    }
  }
});
