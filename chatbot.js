
document.addEventListener("DOMContentLoaded", () => {

    const form = document.getElementById("chatForm");
    const input = document.getElementById("userMessage");
    const messages = document.getElementById("chatMessages");
    const sendButton = document.getElementById("sendButton");

    const conversation = [];

    function addMessage(text, type) {
        const message = document.createElement("div");
        message.className = `message ${type}`;

        const title = document.createElement("strong");
        title.textContent =
            type === "user-message" ? "You" : "HealthMind AI";

        const paragraph = document.createElement("p");
        paragraph.textContent = text;

        message.append(title, paragraph);
        messages.appendChild(message);
        messages.scrollTop = messages.scrollHeight;

        return message;
    }

    async function sendMessage(text) {

        addMessage(text, "user-message");

        conversation.push({
            role: "user",
            content: text
        });

        const loading = addMessage(
            "Analyzing your question and checking health safety...",
            "bot-message"
        );

        sendButton.disabled = true;

        try {
            const response = await fetch(
                `${window.APP_CONFIG.API_BASE_URL}/api/chat`,
                {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({
                        message: text,
                        history: conversation.slice(-10)
                    })
                }
            );

            const data = await response.json();

            if (!response.ok) {
                throw new Error(
                    data.detail || "Unable to process request."
                );
            }

            loading.remove();

            const answer = data.response ||
                "Please try asking your question again.";

            addMessage(answer, "bot-message");

            conversation.push({
                role: "assistant",
                content: answer
            });

        } catch (error) {
            loading.remove();

            addMessage(
                "The AI service is currently unavailable. Please try again later. " +
                error.message,
                "bot-message"
            );

        } finally {
            sendButton.disabled = false;
            input.focus();
        }
    }

    form.addEventListener("submit", async event => {
        event.preventDefault();

        const text = input.value.trim();

        if (!text || sendButton.disabled) return;

        input.value = "";
        await sendMessage(text);
    });

    document.querySelectorAll(".suggestion").forEach(button => {
        button.addEventListener("click", async () => {
            if (sendButton.disabled) return;

            const text = button.textContent.trim();

            await sendMessage(text);
        });
    });

});
