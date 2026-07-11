/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{js,jsx}"],
  theme: {
    extend: {
      colors: {
        ink: "#14171C",
        surface: "#1C2027",
        surface2: "#242933",
        border: "#2E333D",
        ember: "#F2A65A",
        emberDim: "#8A5A2B",
        mint: "#5FBF9B",
        text: "#E8E6E1",
        muted: "#8A8F98",
      },
      fontFamily: {
        display: ["'Space Grotesk'", "sans-serif"],
        body: ["'Inter'", "sans-serif"],
        mono: ["'JetBrains Mono'", "monospace"],
      },
    },
  },
  plugins: [],
};
