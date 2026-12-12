/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ["../templates/**/*.{html,js}"],
  theme: {
    extend: {
      colors: {
        base:    '#1c1612', // page background
        surface: '#272019', // cards, reviews, blobs
        raised:  '#352b21', // navlinks, hover cards
        hover:   '#4a3c2e', // hover states, borders
        active:  '#65523e', // pressed states
        ink:     '#f3ebe0', // main text
        muted:   '#b8a893', // secondary text
        faint:   '#8a7b68', // dates, fine print
        accent:  '#d9893b', // links and highlights
      },
    },
  },
  plugins: [],
};