document.addEventListener("DOMContentLoaded", () => {

    /* =========================
       PROCESSING ELEMENTS
       ========================= */

    const processingOverlay =
        document.getElementById("processingOverlay");

    if (!processingOverlay) {
        return;
    }


    const processingTitle =
        processingOverlay.querySelector(
            ".processing-title"
        );


    const processingLine =
        processingOverlay.querySelector(
            ".processing-line"
        );


    const processingSubtitle =
        processingOverlay.querySelector(
            ".processing-subtitle"
        );


    const processingResult =
        processingOverlay.querySelector(
            ".processing-result"
        );


    const resultIcon =
        processingOverlay.querySelector(
            ".processing-result-icon"
        );


    const resultCategory =
        processingOverlay.querySelector(
            ".processing-result-category"
        );


    const resultMessage =
        processingOverlay.querySelector(
            ".processing-result-message"
        );


    const continueButton =
        processingOverlay.querySelector(
            ".processing-continue"
        );


    /* =========================
       SETTINGS
       ========================= */

    const MIN_PROCESSING_TIME = 1800;

    const SUCCESS_DISPLAY_TIME = 1000;

    const CLOSE_ANIMATION_TIME = 300;


    /* =========================
       STATE
       ========================= */

    let responseData = null;

    let processingStartTime = 0;

    let resultReady = false;

    let canClose = false;


    /* =========================
       SHOW PROCESSING
       ========================= */

    function showProcessing() {

        processingStartTime =
            Date.now();

        responseData = null;

        resultReady = false;

        canClose = false;


        /* Reset result */

        processingResult.className =
            "processing-result";

        resultIcon.textContent =
            "";

        resultCategory.textContent =
            "";

        resultMessage.textContent =
            "";


        /* Reset continue button */

        continueButton.style.display =
            "block";


        /* Reset processing content */

        processingTitle.textContent =
            "Please wait...";

        processingSubtitle.textContent =
            "Securely processing...";


        processingLine.style.display =
            "block";

        processingSubtitle.style.display =
            "block";


        /* Show overlay */

        processingOverlay.classList.add(
            "active"
        );

        processingOverlay.setAttribute(
            "aria-hidden",
            "false"
        );

        document.body.classList.add(
            "processing-active"
        );
    }


    /* =========================
       CHECK RESULT READY
       ========================= */

    function checkResultReady() {

        if (!resultReady) {
            return;
        }


        const elapsed =
            Date.now() -
            processingStartTime;


        const remainingTime =
            MIN_PROCESSING_TIME -
            elapsed;


        if (remainingTime > 0) {

            setTimeout(
                checkResultReady,
                remainingTime
            );

            return;
        }


        showResult();
    }


    /* =========================
       SHOW RESULT
       ========================= */

    function showResult() {

        if (!responseData) {
            return;
        }


        const success =
            responseData.success === true;


        const category =
            responseData.category ||
            "error";


        const message =
            responseData.message ||
            "Something went wrong.";


        const redirectUrl =
            responseData.redirect_url;


        /* =========================
           VALIDATE CATEGORY
           ========================= */

        const allowedCategories = [
            "success",
            "error",
            "warning",
            "info"
        ];


        const safeCategory =
            allowedCategories.includes(
                category
            )
                ? category
                : "error";


        /* =========================
           HIDE PROCESSING UI
           ========================= */

        processingLine.style.display =
            "none";

        processingSubtitle.style.display =
            "none";


        /* =========================
           RESULT ICON
           ========================= */

        if (success) {

            resultIcon.textContent =
                "✓";

        } else if (
            safeCategory === "warning"
        ) {

            resultIcon.textContent =
                "⚠";

        } else {

            resultIcon.textContent =
                "✕";
        }


        /* =========================
           RESULT TEXT
           ========================= */

        resultCategory.textContent =
            safeCategory.toUpperCase();

        resultMessage.textContent =
            message;


        /* =========================
           RESULT CLASSES
           ========================= */

        processingResult.className =
            "processing-result";

        processingResult.classList.add(
            safeCategory
        );

        processingResult.classList.add(
            "show"
        );


        /* =========================
           REDIRECT URL
           ========================= */

        processingOverlay.dataset.redirectUrl =
            redirectUrl || "";


        /* =========================
           SUCCESS
           ========================= */

        if (success) {

            /*
             * Success does not need
             * a Continue button.
             */

            continueButton.style.display =
                "none";


            /*
             * Allow success message
             * to remain visible for 1 second.
             */

            if (redirectUrl) {

                setTimeout(
                    () => {

                        closeProcessing(
                            true
                        );

                    },
                    SUCCESS_DISPLAY_TIME
                );
            }

            return;
        }


        /* =========================
           ERROR / WARNING / INFO
           ========================= */

        continueButton.style.display =
            "block";

        canClose = true;
    }


    /* =========================
       CLOSE PROCESSING
       ========================= */

    function closeProcessing(
        autoRedirect = false
    ) {

        if (
            !canClose &&
            !autoRedirect
        ) {
            return;
        }


        const redirectUrl =
            processingOverlay.dataset
                .redirectUrl;


        /*
         * Disable closing again.
         */

        canClose = false;


        /* Hide overlay */

        processingOverlay.classList.remove(
            "active"
        );

        processingOverlay.setAttribute(
            "aria-hidden",
            "true"
        );

        document.body.classList.remove(
            "processing-active"
        );


        /* =========================
           REDIRECT
           ========================== */

        if (redirectUrl) {

            setTimeout(
                () => {

                    window.location.href =
                        redirectUrl;

                },
                CLOSE_ANIMATION_TIME
            );
        }
    }


    /* =========================
       CONTINUE BUTTON
       ========================= */

    continueButton.addEventListener(
        "click",
        () => {

            closeProcessing();

        }
    );


    /* =========================
       OVERLAY CLICK
       ========================= */

    processingOverlay.addEventListener(
        "click",
        (event) => {

            if (!canClose) {
                return;
            }


            /*
             * Close only when the user
             * clicks outside the result box.
             */

            if (
                event.target ===
                processingOverlay
            ) {

                closeProcessing();

            }
        }
    );


    /* =========================
       FORMS
       ========================= */

    const forms =
        document.querySelectorAll(
            "form[data-processing-form]"
        );


    if (!forms.length) {
        return;
    }


    /* =========================
       FORM SUBMIT
       ========================= */

    forms.forEach(
        (form) => {

            form.addEventListener(
                "submit",
                async (event) => {

                    /*
                     * Stop normal browser
                     * form submission.
                     */

                    event.preventDefault();


                    const submitButton =
                        form.querySelector(
                            'button[type="submit"]'
                        );


                    if (!submitButton) {
                        return;
                    }


                    submitButton.disabled =
                        true;


                    /* Show processing */

                    showProcessing();


                    try {

                        /* =========================
                           COLLECT FORM DATA
                           ========================== */

                        const formData =
                            new FormData(form);


                        /* =========================
                           SEND REQUEST
                           ========================== */

                        const response =
                            await fetch(
                                form.action,
                                {
                                    method:
                                        form.method ||
                                        "POST",

                                    body:
                                        formData
                                }
                            );


                        /* =========================
                           CHECK RESPONSE
                           ========================== */

                        if (!response.ok) {

                            throw new Error(
                                "Server returned an error."
                            );
                        }


                        /* =========================
                           READ JSON
                           ========================== */

                        responseData =
                            await response.json();


                        /* =========================
                           RESULT READY
                           ========================== */

                        resultReady =
                            true;


                        submitButton.disabled =
                            false;


                        checkResultReady();

                    } catch (error) {

                        responseData = {

                            success: false,

                            category: "error",

                            message:
                                "We were unable to process your request. "
                                + "Please try again after a moment.",

                            redirect_url: null
                        };


                        resultReady =
                            true;


                        submitButton.disabled =
                            false;


                        checkResultReady();
                    }
                }
            );
        }
    );

});