document.addEventListener("DOMContentLoaded", () => {

    const flashOverlay = document.querySelector(".flash-overlay");
    const flashContainer = document.querySelector(".flash-container");

    if (!flashOverlay || !flashContainer) {
        return;
    }

    function closeFlash() {
        flashOverlay.remove();
        flashContainer.remove();
    }

    flashOverlay.addEventListener("click", closeFlash);

    flashContainer.addEventListener("click", (event) => {

        event.stopPropagation();

        const closeButton = event.target.closest(".flash-close");

        if (closeButton) {
            closeFlash();
        }
    });

});