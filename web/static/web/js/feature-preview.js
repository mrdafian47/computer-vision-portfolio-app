(function () {
    "use strict";

    const form = document.querySelector("[data-preview-form]");
    if (!form) {
        return;
    }

    const progressDialog = document.getElementById("progress-dialog");
    const resultDialog = document.getElementById("result-dialog");
    const fileInputs = Array.from(form.querySelectorAll('input[type="file"]'));
    const closeButtons = resultDialog.querySelectorAll("[data-result-close]");
    const previewImages = resultDialog.querySelectorAll("[data-preview-image]");
    const previewPlaceholders = resultDialog.querySelectorAll("[data-preview-placeholder]");

    const PROCESSING_DELAY_MS = 800;

    let objectUrls = [];
    let processingTimer = null;

    function revokeObjectUrls() {
        objectUrls.forEach(function (url) {
            URL.revokeObjectURL(url);
        });
        objectUrls = [];
    }

    function clearPreview() {
        window.clearTimeout(processingTimer);
        processingTimer = null;
        revokeObjectUrls();

        previewImages.forEach(function (image) {
            image.removeAttribute("src");
            image.alt = "";
            image.classList.add("hidden");
        });
        previewPlaceholders.forEach(function (placeholder) {
            placeholder.classList.remove("hidden");
        });
    }

    function resetForm() {
        clearPreview();
        form.reset();
    }

    function populatePreview() {
        fileInputs.forEach(function (input, index) {
            const file = input.files && input.files[0];
            const image = previewImages[index];
            const placeholder = previewPlaceholders[index];

            if (!file || !image || !placeholder) {
                return;
            }

            const label =
                input.labels && input.labels[0]
                    ? input.labels[0].textContent.trim()
                    : "uploaded image";

            const url = URL.createObjectURL(file);
            objectUrls.push(url);

            image.src = url;
            image.alt = "Preview of " + label;
            image.classList.remove("hidden");
            placeholder.classList.add("hidden");
        });
    }

    form.addEventListener("submit", function (event) {
        event.preventDefault();

        if (typeof form.reportValidity === "function" && !form.reportValidity()) {
            return;
        }

        progressDialog.showModal();

        processingTimer = window.setTimeout(function () {
            processingTimer = null;
            progressDialog.close();
            populatePreview();
            resultDialog.showModal();
        }, PROCESSING_DELAY_MS);
    });

    // Keep the short processing state visible; Escape is ignored there.
    progressDialog.addEventListener("cancel", function (event) {
        event.preventDefault();
    });

    closeButtons.forEach(function (button) {
        button.addEventListener("click", function () {
            resultDialog.close();
        });
    });

    resultDialog.addEventListener("click", function (event) {
        if (event.target === resultDialog) {
            resultDialog.close();
        }
    });

    // Closing the result restores the page to its first-time state.
    resultDialog.addEventListener("close", resetForm);
})();
