/** @odoo-module **/

document.addEventListener("DOMContentLoaded", function () {
    const steps = document.querySelectorAll(".form-step");
    const menuItems = document.querySelectorAll(".step-menu .list-group-item");
    const submitButton = document.querySelector("#apply-btn");
    let currentStep = 0;

    function showStep(index) {
        steps.forEach((step, i) => {
            step.classList.toggle("d-none", i !== index);
        });
        menuItems.forEach((item, i) => {
            item.classList.toggle("active", i === index);
        });
        currentStep = index;
    }

    document.querySelectorAll(".next-step").forEach(btn => {
        btn.addEventListener("click", () => {
            if (currentStep < steps.length - 1) showStep(currentStep + 1);
        });
    });

    document.querySelectorAll(".prev-step").forEach(btn => {
        btn.addEventListener("click", () => {
            if (currentStep > 0) showStep(currentStep - 1);
        });
    });

    menuItems.forEach((item, index) => {
        item.addEventListener("click", () => {
            showStep(index);
        });
    });

    // 💡 Handle form submission: jump to first invalid field
    if (submitButton) {
        submitButton.addEventListener("click", function (e) {
            // Allow Odoo's normal validation to run first
            setTimeout(() => {
                const firstInvalid = document.querySelector(".is-invalid");
                if (firstInvalid) {
                    // Find which step contains the invalid field
                    const stepContainingError = [...steps].findIndex(step =>
                        step.contains(firstInvalid)
                    );
                    if (stepContainingError !== -1 && stepContainingError !== currentStep) {
                        showStep(stepContainingError);
                        firstInvalid.scrollIntoView({ behavior: "smooth", block: "center" });
                    }
                }
            }, 100); // Slight delay to allow Odoo to add is-invalid classes
        });
    }

    showStep(currentStep);
});
