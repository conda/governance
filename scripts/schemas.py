# /// script
# dependencies = [
#   "pydantic>=2,<3",
# ]
# ///

from typing import Annotated, Literal

from pydantic import (
    BaseModel,
    ConfigDict,
    EmailStr,
    Field,
    HttpUrl,
)


class Resources(BaseModel):
    """
    Defines the responsibilities of a Conda sub-team.
    This structure is nested within the main CondaSubTeam model.
    """

    model_config = ConfigDict(extra="forbid", use_attribute_docstrings=True)
    teams: (
        list[
            Annotated[
                str,
                Field(pattern=r"^[a-zA-Z0-9\-_\.\+]{1,128}/[a-zA-Z0-9\-_]{1,128}$"),
            ]
        ]
        | None
    ) = ...
    "The Github team (or teams, across different organizations) representing this team."
    repos: (
        list[
            Annotated[
                str,
                Field(pattern=r"^[a-zA-Z0-9\-_\.\+]{1,128}/[a-zA-Z0-9\-_\.\+]{1,128}$"),
            ]
        ]
        | None
    ) = ...
    """The GitHub repositories this team owns or has write access to."""
    repos_in: (
        list[
            Annotated[
                str,
                Field(
                    pattern=r"^[a-zA-Z0-9\-_\.\+]{1,128}/[a-zA-Z0-9\-_\.\+\*\?\[\]!]{1,128}$"
                ),
            ]
        ]
        | None
    ) = None
    """
    Glob patterns (`org/name`, e.g. `conda-forge/*-feedstock`) of repositories this team can
    also have write access to without listing them in `repos`, e.g. because access is granted
    elsewhere (like feedstocks listing the team in `extra.maintainers`). The repositories in
    `repos` must still be accessible. Without `repos_in`, `repos` must match exactly."""
    orgs: list[Annotated[str, Field(pattern=r"^[a-zA-Z0-9\-_\.\+]{1,128}$")]] | None = (
        None
    )
    """
    The GitHub organizations this team administers. The owners of each organization
    must be exactly the (non-emeritus) members of the teams listing it here.
    """
    other: list[HttpUrl] | None = ...
    """Other responsibilities of this team"""


class Membership(BaseModel):
    """
    Additional membership rules
    """

    model_config = ConfigDict(extra="forbid", use_attribute_docstrings=True)

    eligible: (
        list[
            Annotated[
                str, Field(pattern=r"^([a-zA-Z0-9\-_]+/)*[a-zA-Z0-9\-_]+\.ya?ml$")
            ]
        ]
        | None
    ) = Field(None, min_length=1)
    """
    Only members mentioned in these YAML files are eligible to join. Use filenames, like
    `steering-council.yml`.
    """

    on_outdated: Literal["error", "warning"] = "error"
    """
    How to report differences between `members` and the GitHub team(s). Use `warning`
    for teams whose members join and leave freely, so `members` can lag behind.
    """


class MemberDetails(BaseModel):
    """
    Defines the contact details of a team member.
    """

    model_config = ConfigDict(extra="forbid", use_attribute_docstrings=True)

    full_name: str | None = ...
    """Full name of the member."""
    email: EmailStr | None = ...
    """Email address of the member."""
    funder: str | None = ...
    """Employer or sponsor for the time allocated to the project."""
    pronouns: str | None = ...
    """Pronouns of the member."""
    decision: HttpUrl | list[HttpUrl] | None = ...
    """URL pointing to the record of the membership decision"""


class CondaSubTeam(BaseModel):
    """
    Model for defining Conda Sub-Teams based on the governance structure.
    """

    model_config = ConfigDict(
        title="Conda Sub-Teams", extra="forbid", use_attribute_docstrings=True
    )

    name: str = Field(..., pattern=r"^[a-zA-Z0-9\-_]{1,128}$")
    """The team name as per the governance (no organization name!)."""

    dissolved: bool = False
    """Whether the team has been dissolved"""

    description: str = Field(..., min_length=0, max_length=255)
    """The team description in GitHub"""

    charter: Literal[
        "council",
        "dynamic-subteam",
        "static-subteam",
        "community-project",
        "federated-project",
        "incubated-project",
        "unknown",
    ] = ...
    """
    The team and charter type, see [dynamic](https://github.com/conda/governance#dynamic-charter),
    [static](https://github.com/conda/governance#static-charter),
    and [project](https://github.com/conda/governance#project-teams-details) requirements.
    """

    details: str | None = ...
    """
    Additional documentation for the team (membership requirements, responsibilities,
    onboarding guides, escalation procedures, etc) or a reference to the location
    where such information is discussed.
    """

    resources: Resources = ...
    """Resources owned by the team (Github teams, repos, service accounts, etc)"""

    membership: Membership | None = None
    """
    Membership rules. When omitted, the members must match the GitHub team(s) exactly.
    """

    links: list[HttpUrl] = ...
    """Important links, e.g. the issue/PR proposing the team creation"""

    members: dict[str, MemberDetails | list[HttpUrl] | HttpUrl | None] = ...
    """
    Maps username to its details or, in its simplified form, a URL pointing
    to the record(s) of the decision adding them to the team.
    """

    emeritus: dict[str, MemberDetails | list[HttpUrl] | HttpUrl | None] | None = ...
    """
    Maps username to its details or, in its simplified form, a URL pointing
    to the record of the decision removing them from the team.
    """


if __name__ == "__main__":
    import json
    from pathlib import Path

    schema = CondaSubTeam.model_json_schema()
    (Path(__file__).parents[1] / "teams" / "teams.schema.json").write_text(
        json.dumps(schema, indent=2) + "\n"
    )
