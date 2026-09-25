document.addEventListener(
    "DOMContentLoaded",
    () => {

        const pageLoader =
            document.getElementById("pageLoader");


        if (!pageLoader) {
            return;
        }


        function showPageLoader() {

            pageLoader.hidden = false;

            pageLoader.setAttribute(
                "aria-hidden",
                "false"
            );

            document.body.classList.add(
                "page-loader-active"
            );
        }


        const loaderLinks =
            document.querySelectorAll(
                "a[data-page-loader]"
            );


        loaderLinks.forEach(
            (link) => {

                link.addEventListener(
                    "click",
                    (event) => {

                        event.preventDefault();


                        const url =
                            link.href;


                        showPageLoader();


                        setTimeout(
                            () => {

                                window.location.href =
                                    url;

                            },
                            100
                        );

                    }
                );

            }
        );

    }
);

window.addEventListener(
    "pageshow",
    () => {

        const pageLoader =
            document.getElementById("pageLoader");

        if (!pageLoader) {
            return;
        }

        pageLoader.hidden = true;

        pageLoader.setAttribute(
            "aria-hidden",
            "true"
        );

        document.body.classList.remove(
            "page-loader-active"
        );

    }
);