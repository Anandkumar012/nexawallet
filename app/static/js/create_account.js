document.addEventListener(
    "DOMContentLoaded",
    () => {

        /* =====================================
           ACCOUNT TYPE
        ====================================== */

        const accountType =
            document.getElementById(
                "account_type"
            );

        const businessSection =
            document.getElementById(
                "businessSection"
            );


        function updateBusinessSection() {

            if (
                accountType.value ===
                "current"
            ) {

                businessSection.hidden =
                    false;

            } else {

                businessSection.hidden =
                    true;

            }

        }


        accountType.addEventListener(
            "change",
            updateBusinessSection
        );


        updateBusinessSection();

    }
);