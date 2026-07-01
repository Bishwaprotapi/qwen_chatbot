async function sendMessage() {

    let input =
        document.getElementById(
            "message"
        );

    let message =
        input.value.trim();

    if (!message) {
        return;
    }

    let chatBox =
        document.getElementById(
            "chat-box"
        );

    chatBox.innerHTML += `
        <div class="user">
            <b>You:</b> ${message}
        </div>
    `;

    input.value = "";

    try {
        let response =
            await fetch(
                "/chat",
                {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({
                        message: message
                    })
                }
            );

        let data =
            await response.json();

        let botDiv = document.createElement("div");
        botDiv.className = "bot";
        botDiv.innerHTML = "<b>Bot:</b> ";
        let responseSpan = document.createElement("span");
        responseSpan.textContent = data.response;
        botDiv.appendChild(responseSpan);
        chatBox.appendChild(botDiv);

    } catch (error) {
        console.error(error);

        chatBox.innerHTML += `
            <div class="bot">
                <b>Bot:</b>
                Error connecting server
            </div>
        `;
    }

    chatBox.scrollTop =
        chatBox.scrollHeight;
}