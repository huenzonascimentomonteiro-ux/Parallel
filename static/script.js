const textInput = document.getElementById("textInput");
const output = document.getElementById("output");

// Get text content from .txt file
textInput.addEventListener("change", async () => {

    const file = textInput.files[0];

    if (file) {
        const text = await file.text();  
        // Send text for app.py 
        const response = await fetch("/generate", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({text: text})      
        })

        // Get what generate_content() return
        const data = await response.json();

        // Put this content in <pre> for visualize
        output.textContent = data.result;
    };
});