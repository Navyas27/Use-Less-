/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{js,jsx}"],
  theme: {
    extend: {
      colors: {
        primary: {
          50: '#f2f6f4',
          100: '#e1ede6',
          200: '#c5dcd0',
          300: '#9ec3b2',
          400: '#75a590',
          500: '#578369',
          600: '#456a53',
          700: '#355342',
          800: '#2b4436',
          900: '#24382d',
        },
        green: {
          50: '#f2f6f4',
          100: '#e1ede6',
          200: '#c5dcd0',
          300: '#9ec3b2',
          400: '#75a590',
          500: '#578369',
          600: '#456a53',
          700: '#355342',
          800: '#2b4436',
          900: '#24382d',
        },
        beige: '#EDE8D0',
      },
      fontFamily: {
        sans: ["Inter", "system-ui", "sans-serif"],
      },
    },
  },
  plugins: [],
};
