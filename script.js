async function analyseChess() {

    const container = document.getElementById("result-container");

    container.innerHTML = "<p>Analysing Chess environment...</p>";

    try {

        const response = await fetch("/classify");

        if (!response.ok) {
            throw new Error("Unable to classify environment");
        }

        const results = await response.json();

        container.innerHTML = "";

        results.forEach(item => {

            const card = document.createElement("div");

            card.className = "result-card";

            card.innerHTML = `
                <h3>${item.property}</h3>

                <p><strong>Classification:</strong>
                ${item.classification}</p>

                <p><strong>Condition:</strong>
                ${item.condition}</p>

                <p><strong>Justification:</strong>
                ${item.reason}</p>
            `;

            container.appendChild(card);

        });

    } catch (error) {

        container.innerHTML =
            "<p>Something went wrong. Please check the Flask server.</p>";

        console.error(error);
    }
}