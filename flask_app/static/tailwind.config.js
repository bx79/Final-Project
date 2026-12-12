/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ["../templates/**/*.{html,js}"],
  theme: {
    extend: {
      colors: {
        base:    '#e8d9b8', // page background: light sand
        surface: '#dccaa2', // cards, reviews, blobs: darker sand
        raised:  '#cfba8f', // navlinks, hover cards: dune
        hover:   '#bfa878', // hover states: tan
        active:  '#a89060', // pressed states: camel
        ink:     '#2b2118', // main text: dark brown
        muted:   '#5c4a36', // secondary text
        faint:   '#7a6850', // dates, fine print
        accent:  '#a8531a', // highlights: burnt orange (darker for contrast on light)
      },
    },
  },
  plugins: [],
};