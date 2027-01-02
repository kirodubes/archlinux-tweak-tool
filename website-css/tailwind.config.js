/** @type {import('tailwindcss').Config} */
// Same colours as kiroproject.be: every colour is a CSS variable from docs/css/style.css, so the light look needs no own version.
const scale = (name, steps) => Object.fromEntries(steps.map(n => [n, `rgb(var(--${name}-${n}) / <alpha-value>)`]));

module.exports = {
  // website-i18n.py writes the language menu
  content: { relative: true, files: ['../docs/index.html', '../docs/assets/js/site.js', '../website-i18n.py'] },
  theme: {
    extend: {
      colors: {
        accent: scale('accent', [200, 300, 400, 500]),
        slate: scale('slate', [50, 100, 200, 300, 400, 500, 600, 700, 800, 900, 950]),
      },
    },
  },
  plugins: [],
};
