# SPDX-FileCopyrightText: 2016-2022 CERN.
# SPDX-License-Identifier: MIT

"""Utilities."""

from decimal import ROUND_HALF_UP, Decimal

from flask import session
from flask_principal import Identity
from invenio_accounts.models import Role
from invenio_accounts.proxies import current_db_change_history

from .generators import CommunityRoleNeed
from .proxies import current_communities, current_identities_cache

IDENTITY_KEY = "user-communities:"


def load_community_needs(identity):
    """Add community-related needs to the freshly loaded identity.

    Note that this function is intended to be called as handler for the
    identity-loaded signal, where we don't have control over the handler
    execution order.
    Thus, the given identity may not be fully initialized and still missing
    some needs (e.g. 'authenticated_user'), so we cannot rely on high-level
    service functions because permission checks may fail.
    """
    if identity.id is None:
        # no user is logged in
        return

    # Cache keys
    #
    # The cache of communities must be invalidated on:
    # 1) on creation of a community (likely this one is modelled via membership
    #    in the future).
    # 2) add/remove/change of membership
    #
    # We construct the cache key for each membership entity (e.g. user,
    # role, system role). This way, once a membership is added/removed/updated
    # we can cache the list of associated communities for this entity.
    # Once a user logs in, we get the cache for each of the membership
    # entities and combine it into a single list.

    # Currently, only users are supported (no roles or system roles)
    cache_key = identity_cache_key(identity)
    community_roles = current_identities_cache.get(cache_key)
    if community_roles is None:
        # aka Member.get_memberships(identity)
        roles_ids = session.get("unmanaged_roles_ids", [])

        member_cls = current_communities.service.members.config.record_cls
        managed_community_roles = member_cls.get_memberships(identity)
        unmanaged_community_roles = member_cls.get_memberships_from_group_ids(
            identity, roles_ids
        )
        community_roles = managed_community_roles + unmanaged_community_roles

        for community_id, role in community_roles:
            current_identities_cache.append(community_id, identity.id)
            # Add community needs to identity
            identity.provides.add(CommunityRoleNeed(community_id, role))

        current_identities_cache.set(
            cache_key,
            community_roles,
        )
    else:
        # Add community needs to identity
        for community_id, role in community_roles:
            identity.provides.add(CommunityRoleNeed(community_id, role))


def on_user_membership_change(identity=None):
    """Handler called when a user membership is changed."""
    if identity is not None:
        current_identities_cache.delete(identity_cache_key(identity))


def on_group_membership_change(community_id):
    """Handler called when a group membership is changed."""
    community_identities_cache = current_identities_cache.get(community_id)
    if community_identities_cache:
        for identity in community_identities_cache:
            on_user_membership_change(Identity(identity))


def identity_cache_key(identity):
    """Make the cache key for storing the communities for a user."""
    return f"{IDENTITY_KEY}{identity.id}"


def on_datastore_post_commit(sender, session):
    """Clears the cache for the user identity."""
    sid = id(session)
    if current_db_change_history.sessions.get(sid):
        for user_id in current_db_change_history.sessions[sid].updated_users:
            on_user_membership_change(Identity(user_id))

        for user_id in current_db_change_history.sessions[sid].deleted_users:
            on_user_membership_change(Identity(user_id))

        for role_id in current_db_change_history.sessions[sid].deleted_roles:
            role = Role.query.filter_by(id=role_id).one_or_none()
            users = role.users.all()
            for user in users:
                on_user_membership_change(Identity(user.id))


# Class to handle community types
class CommunityType:
    person = "person"
    expert = "expert"
    community = "community"
    organization = "organization"
    r_and_i_group = "r&i-group"
    # Names shown to users, by type id. R&I groups are plain communities for
    # the API and routes (get_singular/get_plural fall back to "community"),
    # so they only appear here; other vocabulary types (project, topic,
    # event) show as "community".
    labels = {
            person: ("expert", "experts"),
            expert: ("expert", "experts"),
            community: ("community", "communities"),
            organization: ("organization", "organizations"),
            r_and_i_group: ("R&I group", "R&I groups"),
        }
    singulars = {
            person: person,
            expert: expert,
            community: community,
            organization: organization,
        }
    plurals = {
            person: "persons",
            expert: "experts",
            community: "communities",
            organization: "organizations",
        }
    def __init__(self, i_type=community):
        self.community_type = i_type

    def get_community_type_for_ui(self, for_ui: bool) -> str:
        a_community_type = self.community_type
        if for_ui and a_community_type == self.person:
            a_community_type = self.expert
        return a_community_type

    def get_singular(self, for_ui=False):
        a_community_type = self.get_community_type_for_ui(for_ui)
        return self.singulars.get(a_community_type, self.singulars[self.community])

    def get_plural(self, for_ui=False):
        a_community_type = self.get_community_type_for_ui(for_ui)
        return self.plurals.get(a_community_type, self.plurals[self.community])

    def get_singular_capitalized(self, for_ui=False):
        return self.get_singular(for_ui).capitalize()

    def get_plural_capitalized(self, for_ui=False):
        return self.get_plural(for_ui).capitalize()

    def get_label(self):
        """Display name, e.g. "expert", "R&I group" (lowercase except acronyms)."""
        return self.labels.get(self.community_type, self.labels[self.community])[0]

    def get_plural_label(self):
        return self.labels.get(self.community_type, self.labels[self.community])[1]

    def get_label_capitalized(self):
        label = self.get_label()
        return label[:1].upper() + label[1:]

    def get_plural_label_capitalized(self):
        label = self.get_plural_label()
        return label[:1].upper() + label[1:]

    def get_search_config_name(self):
        """Search page configuration, e.g. COMMUNITIES_PERSONS_SEARCH."""
        if self.community_type == self.r_and_i_group:
            return "COMMUNITIES_R_AND_I_GROUPS_SEARCH"
        return "COMMUNITIES_" + self.get_plural().upper() + "_SEARCH"

    # Route suffixes ("_persons"): empty for every type served by the plain
    # communities routes, R&I groups and other vocabulary types included.
    def get_singular_with_prefix_or_empty(self,prefix='', for_ui=False):
        return prefix+self.get_singular(for_ui) if self.get_singular() != self.community else ""

    def get_plural_with_prefix_or_empty(self,prefix='', for_ui=False):
        return prefix+self.get_plural(for_ui) if self.get_singular() != self.community else ""


def humanize_byte_size(size):
    """Converts bytes to largest unit (e.g., KB, MB, GB)."""
    BYTES_PER_UNIT = 1000
    s = Decimal(size)
    q = Decimal("0.00")
    for unit in ["B", "KB", "MB", "GB", "TB", "PB"]:
        if s < BYTES_PER_UNIT:
            return s.quantize(q, rounding=ROUND_HALF_UP), unit
        s /= BYTES_PER_UNIT


expertise_thematic_options = {
    "1135": "agricultural sciences",
    "1174": "engineering and technology",
    "1383": "humanities",
    "1450": "medical and health sciences",
    "1627": "natural sciences",
    "2019": "social sciences"
}


def slugify_name(user_name):
    return user_name.lower().replace(" ", "-").replace("_", "-")