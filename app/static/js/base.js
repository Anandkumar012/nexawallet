document.addEventListener(
            "DOMContentLoaded",
            () => {


                const menuToggle =
                    document.getElementById(
                        "menuToggle"
                    );


                const navLinks =
                    document.getElementById(
                        "navLinks"
                    );


                const overlay =
                    document.getElementById(
                        "mobileOverlay"
                    );


                /* =========================
                   OPEN
                ========================= */

                function openMenu() {

                    navLinks.classList.add(
                        "active"
                    );

                    overlay.classList.add(
                        "active"
                    );

                    menuToggle.innerHTML =
                        "&#10005;";

                    menuToggle.setAttribute(
                        "aria-expanded",
                        "true"
                    );
                }


                /* =========================
                   CLOSE
                ========================= */

                function closeMenu() {

                    navLinks.classList.remove(
                        "active"
                    );

                    overlay.classList.remove(
                        "active"
                    );

                    menuToggle.innerHTML =
                        "&#9776;";

                    menuToggle.setAttribute(
                        "aria-expanded",
                        "false"
                    );
                }


                /* =========================
                   MENU BUTTON
                ========================= */

                menuToggle.addEventListener(
                    "click",
                    () => {

                        if (
                            navLinks.classList.contains(
                                "active"
                            )
                        ) {

                            closeMenu();

                        } else {

                            openMenu();

                        }

                    }
                );


                /* =========================
                   OVERLAY CLICK
                ========================= */

                overlay.addEventListener(
                    "click",
                    closeMenu
                );


                /* =========================
                   NAV ITEMS
                ========================= */

                const items =
                    document.querySelectorAll(
                        ".nav-item"
                    );


                items.forEach(item => {

                    item.addEventListener(
                        "click",
                        function () {


                            items.forEach(i => {

                                i.classList.remove(
                                    "active"
                                );

                            });


                            this.classList.add(
                                "active"
                            );


                            closeMenu();

                        }
                    );

                });

            }
        );