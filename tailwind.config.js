/** @type {import('tailwindcss').Config} */
module.exports = {
    content: [
        './templates/**/*.html',
        './apps/**/templates/**/*.html',
        './src/**/*.{js,jsx,ts,tsx}',
    ],
    darkMode: 'class',
    theme: {
        extend: {
            // Custom theme extensions are defined in src/css/style.css using @theme
            // This config is for content scanning and plugin configuration
        },
    },
    plugins: [
        require('@tailwindcss/forms'),
    ],
    safelist: [
        "bg-blue-500",
        "bg-green-500",
        "bg-red-500",
        "bg-yellow-500",
        "group-hover:bg-blue-600",
        "group-hover:bg-green-600",
    ]
}
