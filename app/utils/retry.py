import time


def retry(
    operation,
    should_retry,
    attempts=3,
    delay=1
):
    """
    Kisi operation ko retry karta hai.

    operation:
        Jo function execute karna hai.

    should_retry:
        Ye decide karega ki result ko dobara try karna hai ya nahi.

    attempts:
        Maximum total attempts.

    delay:
        Har retry ke beech wait time in seconds.

    Returns:
        Operation ka final result.
    """

    if attempts < 1:
        raise ValueError("attempts must be at least 1")

    if delay < 0:
        raise ValueError("delay cannot be negative")

    for attempt in range(attempts):

        result = operation()

        # Agar retry ki zarurat nahi hai,
        # turant result return karo.
        if not should_retry(result):
            return result

        # Last attempt ke baad wait nahi karna.
        if attempt == attempts - 1:
            return result

        time.sleep(delay)

    return result