document.addEventListener(
    "DOMContentLoaded",
    () => {

        const emailInput =
            document.getElementById("email");

        const verifyEmailBtn =
            document.getElementById("verifyEmailBtn");

        const otpBox =
            document.getElementById("otpBox");

        const emailOtp =
            document.getElementById("emailOtp");

        const confirmOtpBtn =
            document.getElementById("confirmOtpBtn");

        const emailMessage =
            document.getElementById("emailMessage");

        const csrfToken =
            document.querySelector(
                'meta[name="csrf-token"]'
            ).content;


        let otpCooldownTimer = null;


        /* =========================
           OTP COOLDOWN
        ========================= */

        function startOtpCooldown(seconds) {

            verifyEmailBtn.disabled = true;

            let remaining = seconds;

            verifyEmailBtn.textContent =
                `Resend OTP in ${remaining}s`;


            otpCooldownTimer =
                setInterval(
                    () => {

                        remaining--;


                        if (remaining <= 0) {

                            clearInterval(
                                otpCooldownTimer
                            );

                            otpCooldownTimer = null;

                            verifyEmailBtn.disabled =
                                false;

                            verifyEmailBtn.textContent =
                                "Resend OTP";

                            return;
                        }


                        verifyEmailBtn.textContent =
                            `Resend OTP in ${remaining}s`;

                    },
                    1000
                );
        }


        /* =========================
           SEND OTP
        ========================= */

        verifyEmailBtn.addEventListener(
            "click",
            async () => {

                const email =
                    emailInput.value.trim();


                if (!email) {

                    emailMessage.textContent =
                        "Please enter your email address.";

                    emailMessage.style.color =
                        "#ff4d4d";

                    return;
                }


                /* -------------------------
                   LOADING STATE
                ------------------------- */

                verifyEmailBtn.disabled = true;

                verifyEmailBtn.classList.add(
                    "loading"
                );

                verifyEmailBtn.innerHTML =
                    'Sending OTP <span class="otp-spinner"></span>';


                emailMessage.textContent = "";


                try {

                    const response =
                        await fetch(
                            window.appUrls.sendOtp,
                            {
                                method: "POST",

                                headers: {
                                    "Content-Type":
                                        "application/json",

                                    "X-CSRFToken":
                                        csrfToken
                                },

                                body: JSON.stringify({
                                    email: email ,
                                    purpose:"account_creation"
                                })
                            }
                        );


                    const data =
                        await response.json();


                    /* -------------------------
                       OTP SENT
                    ------------------------- */

                    if (
                        response.ok &&
                        data.success
                    ) {

                        verifyEmailBtn.classList.remove(
                            "loading"
                        );


                        otpBox.hidden = false;


                        emailMessage.textContent =
                            data.message;

                        emailMessage.style.color =
                            "#f5b900";


                        emailOtp.focus();


                        startOtpCooldown(
                            data.cooldown
                        );


                        return;
                    }


                    /* -------------------------
                       SERVER ERROR
                    ------------------------- */

                    verifyEmailBtn.classList.remove(
                        "loading"
                    );

                    verifyEmailBtn.disabled =
                        false;

                    verifyEmailBtn.textContent =
                        "Verify";


                    emailMessage.textContent =
                        data.message;

                    emailMessage.style.color =
                        "#ff4d4d";

                }

                catch (error) {

                    console.error(
                        "OTP Error:",
                        error
                    );


                    /* -------------------------
                       REQUEST ERROR
                    ------------------------- */

                    verifyEmailBtn.classList.remove(
                        "loading"
                    );

                    verifyEmailBtn.disabled =
                        false;

                    verifyEmailBtn.textContent =
                        "Verify";


                    emailMessage.textContent =
                        "Unable to send OTP. Please try again.";

                    emailMessage.style.color =
                        "#ff4d4d";
                }
            }
        );


        /* =========================
           VERIFY OTP
        ========================= */

        confirmOtpBtn.addEventListener(
            "click",
            async () => {

                const email =
                    emailInput.value.trim();

                const otp =
                    emailOtp.value.trim();


                if (!otp) {

                    emailMessage.textContent =
                        "Please enter the OTP.";

                    emailMessage.style.color =
                        "#ff4d4d";

                    return;
                }


                confirmOtpBtn.disabled =
                    true;

                confirmOtpBtn.textContent =
                    "Verifying...";


                try {

                    const response =
                        await fetch(
                            window.appUrls.verifyOtp,
                            {
                                method: "POST",

                                headers: {
                                    "Content-Type":
                                        "application/json",

                                    "X-CSRFToken":
                                        csrfToken
                                },

                                body: JSON.stringify({
                                    email: email,
                                    otp: otp,
                                    purpose : "account_creation"
                                })
                            }
                        );


                    const data =
                        await response.json();


                    /* -------------------------
                       OTP VERIFIED
                    ------------------------- */

                    if (
                        response.ok &&
                        data.success
                    ) {

                        if (otpCooldownTimer) {

                            clearInterval(
                                otpCooldownTimer
                            );

                            otpCooldownTimer =
                                null;
                        }


                        verifyEmailBtn.classList.remove(
                            "loading"
                        );

                        verifyEmailBtn.disabled =
                            true;

                        verifyEmailBtn.textContent =
                            "✓ Verified";


                        emailInput.readOnly =
                            true;


                        otpBox.hidden =
                            true;


                        emailMessage.textContent =
                            data.message;

                        emailMessage.style.color =
                            "#f5b900";


                        confirmOtpBtn.disabled =
                            false;

                        confirmOtpBtn.textContent =
                            "Verify OTP";
                            
                            /* =================================
       OTP VERIFIED EVENT
    ================================= */

    document.dispatchEvent(
        new CustomEvent(
            "otpVerified"
        )
    );


                        return;
                    }


                    /* -------------------------
                       INVALID OTP
                    ------------------------- */

                    emailMessage.textContent =
                        data.message ||
                        "Invalid OTP.";

                    emailMessage.style.color =
                        "#ff4d4d";


                    confirmOtpBtn.disabled =
                        false;

                    confirmOtpBtn.textContent =
                        "Verify OTP";

                }

                catch (error) {

                    console.error(
                        "OTP Verification Error:",
                        error
                    );


                    emailMessage.textContent =
                        "Unable to verify OTP. Please try again.";

                    emailMessage.style.color =
                        "#ff4d4d";


                    confirmOtpBtn.disabled =
                        false;

                    confirmOtpBtn.textContent =
                        "Verify OTP";
                }
            }
        );
    }
);