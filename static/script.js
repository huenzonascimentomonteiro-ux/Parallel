
const fileInput = document.getElementById("fileInput");
const preview = document.getElementById("preview");

fileInput.addEventListener("change", function() {
    const file = fileInput.files[0];

    if (file) {
        preview.src = URL.createObjectURL(file);
    }
});