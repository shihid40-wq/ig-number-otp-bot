console.log("IG Number OTP Bot Loaded");

async function getNumber() {
    const rangeInput = document.getElementById("range");
    const numberText = document.getElementById("number");

    const rid = rangeInput.value.trim();

    if (!rid) {
        numberText.textContent = "Please enter a Range / RID";
        return;
    }

    numberText.textContent = "Loading number...";

    try {
        const response = await fetch("/get-number", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                rid: rid
            })
        });

        const data = await response.json();

        console.log(data);

        if (!response.ok) {
            numberText.textContent =
                data.message || data.error || "Failed to get number";
            return;
        }

        numberText.textContent = JSON.stringify(data);

    } catch (error) {
        console.error(error);

        numberText.textContent =
            "Server error. Please try again.";
    }
}
