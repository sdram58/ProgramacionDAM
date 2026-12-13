import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

// https://astro.build/config
export default defineConfig({
  site: 'https://sdram58.github.io',
  base: '/ProgramacionDAM',
  integrations: [
    starlight({
      title: 'Programacion - 1º DAM semipresencial',
      defaultLocale: 'root',
      locales: {
        root: {
          label: 'Castellano',
          lang: 'es',
        },
      },
      customCss: [
        './src/styles/custom.css',
      ],
      sidebar: [
        {
          label: '🚀 01. Introducción a la programación',
          collapsed: true,
          items: [
            { label: '📖 Teoría y Contenidos', link: '/ud01/' },
            {
              label: '📝 Boletines de Ejercicios',
              collapsed: true,
              items: [
                { label: 'Boletín Inicial', link: '/ud01/boletin-01-inicial/' },
                { label: 'Boletín Inicial (Resuelto)', link: '/ud01/boletin-01-inicial-resuelto/' },
                { label: 'Boletín Intermedio', link: '/ud01/boletin-01-intermedio/' },
                { label: 'Boletín Intermedio (Resuelto)', link: '/ud01/boletin-01-intermedio-resuelto/' },
                { label: 'Retos y Extras', link: '/ud01/boletin-01-extras/' },
              ],
            },
          ],
        },
        {
          label: '🔤 02. Primeros pasos con Java',
          collapsed: true,
          items: [
            { label: '📖 Teoría y Contenidos', link: '/ud02/' },
            {
              label: '📝 Boletines de Ejercicios',
              collapsed: true,
              items: [
                { label: 'Boletín Inicial', link: '/ud02/boletin-02-inicial/' },
                { label: 'Boletín Inicial (Resuelto)', link: '/ud02/boletin-02-inicial-resuelto/' },
                { label: 'Boletín Intermedio', link: '/ud02/boletin-02-intermedio/' },
                { label: 'Boletín Intermedio (Resuelto)', link: '/ud02/boletin-02-intermedio-resuelto/' },
                { label: 'Retos y Extras', link: '/ud02/boletin-02-extras/' },
              ],
            },
          ],
        },
        {
          label: '🔀 03. Excepciones, bucles, arrays y métodos',
          collapsed: true,
          items: [
            { label: '📖 Teoría y Contenidos', link: '/ud03/' },
            {
              label: '📝 Boletines de Ejercicios',
              collapsed: true,
              items: [
                { label: 'Boletín Inicial', link: '/ud03/boletin-03-inicial/' },
                { label: 'Boletín Inicial (Resuelto)', link: '/ud03/boletin-03-inicial-resuelto/' },
                { label: 'Boletín Intermedio', link: '/ud03/boletin-03-intermedio/' },
                { label: 'Boletín Intermedio (Resuelto)', link: '/ud03/boletin-03-intermedio-resuelto/' },
                { label: 'Retos y Extras', link: '/ud03/boletin-03-extras/' },
              ],
            },
          ],
        },
        {
          label: '🏗️ 04. Clases y objetos',
          collapsed: true,
          items: [
            { label: '📖 Teoría y Contenidos', link: '/ud04/' },
            {
              label: '📝 Boletines de Ejercicios',
              collapsed: true,
              items: [
                { label: 'Boletín Inicial', link: '/ud04/boletin-04-inicial/' },
                { label: 'Boletín Inicial (Resuelto)', link: '/ud04/boletin-04-inicial-resuelto/' },
                { label: 'Boletín Intermedio', link: '/ud04/boletin-04-intermedio/' },
                { label: 'Boletín Intermedio (Resuelto)', link: '/ud04/boletin-04-intermedio-resuelto/' },
                { label: 'Retos y Extras', link: '/ud04/boletin-04-extras/' },
              ],
            },
          ],
        },
        {
          label: '🧬 05. Programación orientada a objetos avanzada',
          collapsed: true,
          items: [
            { label: '📖 Teoría y Contenidos', link: '/ud05/' },
            {
              label: '📝 Boletines de Ejercicios',
              collapsed: true,
              items: [
                { label: 'Boletín Inicial', link: '/ud05/boletin-05-inicial/' },
                { label: 'Boletín Inicial (Resuelto)', link: '/ud05/boletin-05-inicial-resuelto/' },
                { label: 'Boletín Intermedio', link: '/ud05/boletin-05-intermedio/' },
                { label: 'Boletín Intermedio (Resuelto)', link: '/ud05/boletin-05-intermedio-resuelto/' },
                { label: 'Retos y Extras', link: '/ud05/boletin-05-extras/' },
              ],
            },
          ],
        },
        { label: '📚 06. Genéricos y colecciones de datos', link: '#', attrs: { class: 'sidebar-link-disabled' } },
        { label: '⚡ 07. La API Stream', link: '#', attrs: { class: 'sidebar-link-disabled' } },
        { label: '📁 08. Ficheros y streams', link: '#', attrs: { class: 'sidebar-link-disabled' } },
        { label: '🖼️ 09. Aplicaciones controladas por eventos', link: '#', attrs: { class: 'sidebar-link-disabled' } },
        { label: '🗄️ 10. Trabajar con bases de datos relacionales', link: '#', attrs: { class: 'sidebar-link-disabled' } },
        { label: '🌐 11. Trabajar con bases de datos orientadas a objetos', link: '#', attrs: { class: 'sidebar-link-disabled' } },
      ],
    }),
  ],
});
