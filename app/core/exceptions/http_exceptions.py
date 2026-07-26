class HttpRequestError(Exception):
    """
    Raised when HTTP request execution fails.
    """
    def __init__(self, message: str, url: str | None = None):
        self.url = url

        super().__init__(message)

    def __str__(self):
        if self.url:
            return f"{super().__str__()} | URL: {self.url}"
        return super().__str__()

class ResponseParsingError(Exception):
    """
    Raised when response parsing fails.
    """
    pass