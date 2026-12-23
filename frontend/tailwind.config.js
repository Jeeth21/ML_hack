/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{js,ts,jsx,tsx}"],
  theme: {
    extend: {
      colors: {
        navy: {
          900: "#0F172A",
          800: "#1E3A8A",
          700: "#1D4ED8",
        },
        teal: {
          700: "#0F766E",
          600: "#0D9488",
          50: "#F0FDFA",
        },
      },
    },
  },
  plugins: [],
};
