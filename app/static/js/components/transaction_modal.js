/* =========================================================
   ABC BANK
   TRANSACTION JS

   Handles ONLY:
   - Step 1 → Step 2
   - Step 2 → Step 1
   - Quick amount
   - Step validation
   - Step indicators

   Modal OPEN / CLOSE:
   Existing Modal JS handle karega.

   SERVER REQUEST / RESPONSE:
   Processing JS handle karega.

   IMPORTANT:
   Yahan form submit handle nahi hoga.
========================================================= */


document.addEventListener(
    "DOMContentLoaded",
    () => {

        const forms =
            document.querySelectorAll(
                "[data-transaction-form]"
            );


        forms.forEach(
            (form) => {

                initializeTransactionForm(
                    form
                );

            }
        );

    }
);


/* =========================================================
   INITIALIZE TRANSACTION FORM
========================================================= */

function initializeTransactionForm(form) {

    const track =
        form.querySelector(
            "[data-transaction-track]"
        );


    const steps =
        form.querySelectorAll(
            "[data-transaction-step]"
        );


    if (!track || !steps.length) {
        return;
    }


    /* =====================================================
       START FROM STEP 1
    ====================================================== */

    showTransactionStep(
        form,
        1
    );


    /* =====================================================
       NEXT STEP
    ====================================================== */

    const nextButtons =
        form.querySelectorAll(
            "[data-next-step]"
        );


    nextButtons.forEach(
        (button) => {

            button.addEventListener(
                "click",
                () => {

                    const currentStep =
                        getCurrentTransactionStep(
                            form
                        );


                    if (
                        !validateTransactionStep(
                            form,
                            currentStep
                        )
                    ) {
                        return;
                    }


                    const nextStep =
                        Number(
                            button.dataset.nextStep
                        );


                    if (!nextStep) {
                        return;
                    }


                    showTransactionStep(
                        form,
                        nextStep
                    );

                }
            );

        }
    );


    /* =====================================================
       BACK STEP
    ====================================================== */

    const backButtons =
        form.querySelectorAll(
            "[data-back-step]"
        );


    backButtons.forEach(
        (button) => {

            button.addEventListener(
                "click",
                () => {

                    const backStep =
                        Number(
                            button.dataset.backStep
                        );


                    if (!backStep) {
                        return;
                    }


                    showTransactionStep(
                        form,
                        backStep
                    );

                }
            );

        }
    );


    /* =====================================================
       QUICK AMOUNT
    ====================================================== */

    const quickAmountButtons =
        form.querySelectorAll(
            "[data-quick-amount]"
        );


    const amountInput =
        form.querySelector(
            'input[name="amount"]'
        );


    quickAmountButtons.forEach(
        (button) => {

            button.addEventListener(
                "click",
                () => {

                    if (!amountInput) {
                        return;
                    }


                    const amount =
                        button.dataset.amount;


                    if (!amount) {
                        return;
                    }


                    amountInput.value =
                        amount;


                    amountInput.dispatchEvent(
                        new Event(
                            "input",
                            {
                                bubbles: true
                            }
                        )
                    );


                    amountInput.dispatchEvent(
                        new Event(
                            "change",
                            {
                                bubbles: true
                            }
                        )
                    );


                    /* =========================
                       SELECTED QUICK AMOUNT
                    ========================== */

                    quickAmountButtons.forEach(
                        (item) => {

                            item.classList.remove(
                                "is-selected"
                            );

                        }
                    );


                    button.classList.add(
                        "is-selected"
                    );

                }
            );

        }
    );


    /* =====================================================
       AMOUNT INPUT
    ====================================================== */

    if (amountInput) {

        amountInput.addEventListener(
            "input",
            () => {

                /*
                 * Agar user manually amount
                 * change kare to quick amount
                 * ka selected state remove hoga.
                 */

                quickAmountButtons.forEach(
                    (button) => {

                        button.classList.remove(
                            "is-selected"
                        );

                    }
                );


                /*
                 * Negative amount ko clear
                 * kar do.
                 */

                if (
                    amountInput.value &&
                    Number(amountInput.value) < 0
                ) {

                    amountInput.value = "";

                }

            }
        );

    }


    /* =====================================================
       FORM SUBMIT

       IMPORTANT:

       Yahan koi submit listener nahi hai.

       Final submit button dabne par browser
       normal form submit karega.

       Processing JS:
       - submit event receive karega
       - form data collect karega
       - fetch() karega
       - server response receive karega
       - processing popup handle karega
    ====================================================== */

}


/* =========================================================
   SHOW TRANSACTION STEP
========================================================= */

function showTransactionStep(
    form,
    stepNumber
) {

    const track =
        form.querySelector(
            "[data-transaction-track]"
        );


    const steps =
        form.querySelectorAll(
            "[data-transaction-step]"
        );


    const indicators =
        form.querySelectorAll(
            "[data-step-indicator]"
        );


    if (!track || !steps.length) {
        return;
    }


    const step =
        Number(stepNumber);


    /* =====================================================
       VALID STEP CHECK
    ====================================================== */

    if (
        step < 1 ||
        step > steps.length
    ) {
        return;
    }


    /* =====================================================
       MOVE TRACK

       Har step 100% width ka hai.

       Step 1 = 0%
       Step 2 = -100%
       Step 3 = -200%
       ===================================================== */

    track.style.transform =
        `translateX(-${(step - 1) * 100}%)`;


    /* =====================================================
       UPDATE STEP STATE
    ====================================================== */

    steps.forEach(
        (transactionStep) => {

            const transactionStepNumber =
                Number(
                    transactionStep.dataset
                        .transactionStep
                );


            if (
                transactionStepNumber ===
                step
            ) {

                transactionStep.classList.add(
                    "is-active"
                );

            } else {

                transactionStep.classList.remove(
                    "is-active"
                );

            }

        }
    );


    /* =====================================================
       UPDATE STEP INDICATORS
    ====================================================== */

    indicators.forEach(
        (indicator) => {

            const indicatorStep =
                Number(
                    indicator.dataset
                        .stepIndicator
                );


            indicator.classList.toggle(
                "is-active",
                indicatorStep === step
            );

        }
    );


    /* =====================================================
       STORE CURRENT STEP
    ====================================================== */

    form.dataset.currentStep =
        String(step);

}


/* =========================================================
   GET CURRENT TRANSACTION STEP
========================================================= */

function getCurrentTransactionStep(form) {

    return Number(
        form.dataset.currentStep || 1
    );

}


/* =========================================================
   VALIDATE TRANSACTION STEP
========================================================= */

function validateTransactionStep(
    form,
    stepNumber
) {

    const step =
        form.querySelector(
            `[data-transaction-step="${stepNumber}"]`
        );


    if (!step) {
        return false;
    }


    const fields =
        step.querySelectorAll(
            "input, select, textarea"
        );


    for (
        const field of fields
    ) {

        /*
         * Hidden fields ko validate
         * karne ki zarurat nahi.
         */

        if (field.type === "hidden") {
            continue;
        }


        if (!field.checkValidity()) {

            field.reportValidity();

            return false;

        }

    }


    return true;

}