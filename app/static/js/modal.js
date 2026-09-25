document.addEventListener(
    "DOMContentLoaded",
    () => {

        /* =====================================================
           OPEN MODAL
        ===================================================== */

        function openModal(modal) {

            if (!modal) {
                return;
            }

            modal.classList.add("active");

            modal.setAttribute(
                "aria-hidden",
                "false"
            );

            document.body.style.overflow = "hidden";
        }


        /* =====================================================
           CLOSE MODAL
        ===================================================== */

        function closeModal(modal) {

            if (!modal) {
                return;
            }

            modal.classList.remove("active");

            modal.setAttribute(
                "aria-hidden",
                "true"
            );
            
             /* Clear form data */

    const form =
        modal.querySelector("form");

    if (form) {
        form.reset();
    }


    /* Clear validation errors */

    const errors =
        modal.querySelectorAll(
            ".field-error"
        );

    errors.forEach(
        (error) => {
            error.textContent = "";
        }
    );


            document.body.style.overflow = "";
            
            const url =
    new URL(window.location.href);

url.searchParams.delete("modal");

window.history.replaceState(
    {},
    "",
    url
);
        }


        /* =====================================================
           OPEN BUTTONS
        ===================================================== */

        const openButtons =
            document.querySelectorAll(
                "[data-open-modal]"
            );


        openButtons.forEach(
            (button) => {

                button.addEventListener(
                    "click",
                    (event) => {

                        event.preventDefault();

                        const modalId =
                            button.dataset.openModal;

                        const modal =
                            document.getElementById(
                                modalId
                            );

                        openModal(modal);
                    }
                );

            }
        );


        /* =====================================================
           CLOSE BUTTONS
        ===================================================== */

        const closeButtons =
            document.querySelectorAll(
                "[data-close-modal]"
            );


        closeButtons.forEach(
            (button) => {

                button.addEventListener(
                    "click",
                    () => {

                        const modal =
                            button.closest(
                                '[aria-hidden]'
                            );

                        closeModal(modal);
                    }
                );

            }
        );


        /* =====================================================
           OVERLAY CLOSE
        ===================================================== */

        const overlays =
            document.querySelectorAll(
                "[data-modal-overlay]"
            );


        overlays.forEach(
            (overlay) => {

                overlay.addEventListener(
                    "click",
                    () => {

                        const modal =
                            overlay.closest(
                                '[aria-hidden]'
                            );

                        closeModal(modal);
                    }
                );

            }
        );


        /* =====================================================
           ESCAPE KEY
        ===================================================== */

        document.addEventListener(
            "keydown",
            (event) => {

                if (event.key !== "Escape") {
                    return;
                }


                const activeModal =
                    document.querySelector(
                        '[aria-hidden="false"]'
                    );


                if (activeModal) {

                    closeModal(activeModal);

                }

            }
        );


        /* =====================================================
           OPEN MODAL FROM URL
           Example:
           /hero?modal=login
        ===================================================== */

        const params =
            new URLSearchParams(
                window.location.search
            );
            

        const modalName =
            params.get("modal");



        const modalMap = {

            login: "loginModal" ,
            deposit: "depositModal",
            withdraw: "withdrawModal",
            transfer: "transferModal" 
            

        };


        const modalId =
            modalMap[modalName];


        if (modalId) {

            const modal =
                document.getElementById(
                    modalId
                );

            openModal(modal);
        }

    }
);