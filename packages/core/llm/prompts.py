from dataclasses import dataclass
from string import Formatter


@dataclass(frozen=True, slots=True)
class PromptTemplate:
    """Reusable and versioned provider-neutral prompt."""

    name: str
    version: str
    instructions: str
    user_template: str

    def __post_init__(self) -> None:
        text_fields = {
            "name": self.name,
            "version": self.version,
            "instructions": self.instructions,
            "user_template": self.user_template,
        }

        for field_name, value in text_fields.items():
            if not value.strip():
                raise ValueError(
                    f"{field_name} must not be blank"
                )

        for _, variable, format_spec, conversion in (
            Formatter().parse(self.user_template)
        ):
            if variable is None:
                continue

            if not variable.isidentifier():
                raise ValueError(
                    "prompt variables must be simple identifiers"
                )

            if format_spec or conversion:
                raise ValueError(
                    "prompt variables must not use formatting "
                    "or conversion syntax"
                )

    @property
    def variables(self) -> frozenset[str]:
        """Return variables required by the user template."""

        return frozenset(
            variable
            for _, variable, _, _ in Formatter().parse(
                self.user_template
            )
            if variable is not None
        )

    def render(self, **variables: str) -> str:
        """Render validated user input into the template."""

        provided = frozenset(variables)
        missing = self.variables - provided
        unexpected = provided - self.variables

        if missing:
            raise ValueError(
                "missing prompt variables: "
                + ", ".join(sorted(missing))
            )

        if unexpected:
            raise ValueError(
                "unexpected prompt variables: "
                + ", ".join(sorted(unexpected))
            )

        cleaned_variables: dict[str, str] = {}

        for name, value in variables.items():
            if not isinstance(value, str) or not value.strip():
                raise ValueError(
                    f"prompt variable {name!r} must be "
                    "a nonblank string"
                )

            cleaned_variables[name] = value.strip()

        return self.user_template.format_map(
            cleaned_variables
        )