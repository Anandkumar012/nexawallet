document.addEventListener(
    "DOMContentLoaded",
    () => {

        const step1 =
            document.getElementById(
                "passwordStep1"
            );


        const step2 =
            document.getElementById(
                "passwordStep2"
            );


        const passwordInput =
            document.getElementById(
                "newPassword"
            );


        /*
         * OTP verification successful hone ke baad
         * otp.js is event ko trigger karega.
         */

        document.addEventListener(
            "otpVerified",
            () => {

                step1.hidden =
                    true;

                step2.hidden =
                    false;


                if (passwordInput) {

                    passwordInput.focus();
                }
            }
        );

    }
);