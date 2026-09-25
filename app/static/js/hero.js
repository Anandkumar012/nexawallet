document.addEventListener(
    "DOMContentLoaded",
    () => {

        /* =========================
           MOBILE NAVIGATION
        ========================= */

        const menuToggle =
            document.getElementById("menuToggle");

        const navLinks =
            document.getElementById("navLinks");


        if (menuToggle && navLinks) {

            menuToggle.addEventListener(
                "click",
                () => {

                    const isOpen =
                        navLinks.classList.toggle(
                            "active"
                        );

                    menuToggle.setAttribute(
                        "aria-expanded",
                        isOpen
                    );

                }
            );


            /* Close menu after clicking a link */

            const links =
                navLinks.querySelectorAll("a");

            links.forEach(
                (link) => {

                    link.addEventListener(
                        "click",
                        () => {

                            navLinks.classList.remove(
                                "active"
                            );

                            menuToggle.setAttribute(
                                "aria-expanded",
                                "false"
                            );

                        }
                    );

                }
            );

        }


        /* =========================
           CUSTOMER FEEDBACK SLIDER
        ========================= */

        const feedbackTrack =
            document.getElementById(
                "feedbackTrack"
            );

        const sliderDots =
            document.querySelectorAll(
                ".slider-dot"
            );


        if (
            feedbackTrack &&
            sliderDots.length > 0
        ) {

            let currentSlide = 0;


            function showSlide(slideIndex) {

                currentSlide = slideIndex;


                feedbackTrack.style.transform =
                    `translateX(-${slideIndex * 100}%)`;


                sliderDots.forEach(
                    (dot, index) => {

                        dot.classList.toggle(
                            "active",
                            index === slideIndex
                        );

                    }
                );

            }


            /* -------------------------
               DOT CLICK
            ------------------------- */

            sliderDots.forEach(
                (dot) => {

                    dot.addEventListener(
                        "click",
                        () => {

                            const slideIndex =
                                Number(
                                    dot.dataset.slide
                                );

                            showSlide(slideIndex);

                        }
                    );

                }
            );


            /* -------------------------
               AUTO SLIDE
            ------------------------- */

            setInterval(
                () => {

                    currentSlide++;

                    if (
                        currentSlide >=
                        sliderDots.length
                    ) {
                        currentSlide = 0;
                    }

                    showSlide(currentSlide);

                },
                5000
            );

        }

    }
);