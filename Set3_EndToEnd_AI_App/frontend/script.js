
async function askAI() {

    const question = document.getElementById("question").value.trim();

    const answer = document.getElementById("answer");
    const loading = document.getElementById("loading");
    const button = document.getElementById("askButton");

    // Check empty question
    if (question === "") {
        answer.textContent = "Please enter a question first.";
        return;
    }

    // Show loading message
    loading.textContent = "AI is thinking...";
    button.disabled = true;
    answer.textContent = "";

    try {

        // Send question to Flask Backend
        const response = await fetch("http://127.0.0.1:5000/ask", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                prompt: question
            })

        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Something went wrong.");
        }

        // Display AI answer
        answer.textContent = data.answer;

    }

    catch (error) {

        answer.textContent = "Error: " + error.message;

    }

    finally {

        loading.textContent = "";
        button.disabled = false;

    }

}
