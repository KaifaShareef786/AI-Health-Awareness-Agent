
document.addEventListener("DOMContentLoaded", () => {

    // Theme management
    const themeButton = document.getElementById("themeToggle");

    if (themeButton) {
        const savedTheme = localStorage.getItem("healthmind-theme");

        if (savedTheme === "light") {
            document.body.classList.add("light-theme");
        }

        themeButton.addEventListener("click", () => {
            document.body.classList.toggle("light-theme");

            const theme = document.body.classList.contains("light-theme")
                ? "light"
                : "dark";

            localStorage.setItem("healthmind-theme", theme);
        });
    }

    // Highlight active navigation link
    const currentPage = window.location.pathname.split("/").pop();

    document.querySelectorAll(".navigation a").forEach(link => {
        const href = link.getAttribute("href");

        if (href === currentPage) {
            link.classList.add("active");
        } else {
            link.classList.remove("active");
        }
    });

    // Check backend availability
    async function checkBackend() {
        try {
            const response = await fetch(
                `${window.APP_CONFIG.API_BASE_URL}/health`
            );

            if (!response.ok) {
                throw new Error("Backend unavailable");
            }

            console.log("HealthMind AI backend connected.");
        } catch (error) {
            console.warn("Backend is not connected yet.", error.message);
        }
    }

    checkBackend();

});
