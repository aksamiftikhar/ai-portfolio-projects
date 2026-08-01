class ApplicationError(Exception):
    """
    Base class for errors that belong to our application.

    `public_message` should be safe to show to a user or client.
    """

    error_code = "application_error"
    default_public_message = "An application error occurred."

    def __init__(
        self,
        public_message: str | None = None,
    ) -> None:
        self.public_message = (
            public_message or self.default_public_message
        )

        super().__init__(self.public_message)


class ExternalServiceError(ApplicationError):
    """Raised when an external service gives an unusable response."""

    error_code = "external_service_error"
    default_public_message = (
        "The external service could not be processed."
    )
