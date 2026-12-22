"""Definition of the subcommands available in each CLI command."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from dataclasses import dataclass
from string import Formatter

from rekono.framework.filters import ordering_filter, search_filter


@dataclass(frozen=True)
class Subcommand:
    """Definition of one subcommand.

    The class methods create the most common subcommands, so only their variable parts
    are needed.

    Attributes:
        name: Name used to call the subcommand.
        method: Name of the method that runs it, in the class where it's declared.
        help: Help message.
        action: API action on one entity. For example, "unfix" is
            DELETE /api/<entities>/<id>/fix/, so its method is delete_entity and its
            action, fix. It can include options, like "members/{user}", that are sent
            in the path instead of in the body or the query parameters.
        options: Click decorators of its specific options.
    """

    name: str
    method: str
    help: str
    action: str | None = None
    options: Sequence[Callable] = ()

    @property
    def path_options(self) -> set[str]:
        """Names of the options that are part of the action."""
        return {name for _, name, _, _ in Formatter().parse(self.action or "") if name}

    @classmethod
    def get(cls, help: str, filters: Sequence[Callable] = ()) -> Subcommand:
        """Create the subcommand to get one entity or all that match the filters.

        Args:
            help: Help message.
            filters: Specific filters, that are added to the search and ordering ones.

        Returns:
            The "get" subcommand.
        """
        return cls(
            "get",
            "get_entity",
            help,
            options=[search_filter, ordering_filter, *filters],
        )

    @classmethod
    def create(cls, help: str, options: Sequence[Callable] = ()) -> Subcommand:
        """Create the subcommand to create an entity.

        Args:
            help: Help message.
            options: Options with the entity fields.

        Returns:
            The "create" subcommand.
        """
        return cls("create", "post_entity", help, options=options)

    @classmethod
    def update(cls, help: str, options: Sequence[Callable] = ()) -> Subcommand:
        """Create the subcommand to update an entity.

        Args:
            help: Help message.
            options: Options with the entity fields.

        Returns:
            The "update" subcommand.
        """
        return cls("update", "put_entity", help, options=options)

    @classmethod
    def delete(cls, help: str) -> Subcommand:
        """Create the subcommand to delete an entity.

        Args:
            help: Help message.

        Returns:
            The "delete" subcommand.
        """
        return cls("delete", "delete_entity", help)
