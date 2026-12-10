# SPDX-FileCopyrightText: 2016-2025 CERN.
# SPDX-FileCopyrightText: 2023 Graz University of Technology.
# SPDX-FileCopyrightText: 2023 KTH Royal Institute of Technology.
# SPDX-FileCopyrightText: 2026 Northwestern University.
# SPDX-License-Identifier: MIT

"""Default configuration."""

from datetime import timedelta

from invenio_i18n import lazy_gettext as _
from invenio_requests.services.requests import facets as facets_for_requests

from invenio_communities.communities.records.systemfields.access import (
    RecordSubmissionPolicyEnum,
)
from invenio_communities.communities.services import facets
from invenio_communities.permissions import CommunityPermissionPolicy

COLLECTIONS_PERMISSION_POLICY = CommunityPermissionPolicy
"""Permission policy used by invenio-collections for managing collection trees."""

COMMUNITIES_ROUTES = {
    "frontpage": "/communities",
    "search": "/communities-search",
    "r-and-i-groups-search": "/r-and-i-groups-search",
    "deprecated_search": "/communities/search",
    "new": "/communities-new",
    "deprecated_new": "/communities/new",
    "upload": "/communities/<pid_value>/upload",
    "requests": "/communities/<pid_value>/requests",
    "subcommunities": "/communities/<pid_value>/browse/subcommunities",
    "new_subcommunity": "/communities/<pid_value>/subcommunities/new",
    "settings": "/communities/<pid_value>/settings",
    "settings_privileges": "/communities/<pid_value>/settings/privileges",
    "settings_submission_policy": "/communities/<pid_value>/settings/submission-policy",
    "settings_pages": "/communities/<pid_value>/settings/pages",
    "settings_collections": "/communities/<pid_value>/settings/collections",
    "members": "/communities/<pid_value>/members",
    "invitations": "/communities/<pid_value>/invitations",
    "membership_requests": "/communities/<pid_value>/membership-requests",
    "about": "/communities/<pid_value>/about",
    "curation_policy": "/communities/<pid_value>/curation-policy",
    "frontpage_persons": "/persons",
    "search_persons": "/persons/search",
    "new_persons": "/persons/new",
    "settings_persons": "/persons/<pid_value>/settings",
    "requests_persons": "/persons/<pid_value>/requests",
    "settings_privileges_persons": "/persons/<pid_value>/settings/privileges",
    "settings_submission_policy_persons": "/persons/<pid_value>/settings/submission-policy",
    "settings_pages_persons": "/persons/<pid_value>/settings/pages",
    "members_persons": "/persons/<pid_value>/members",
    "invitations_persons": "/persons/<pid_value>/invitations",
    "about_persons": "/persons/<pid_value>/about",
    "persons_profile": "/persons/<pid_value>/profile",
    "curation_policy_persons": "/persons/<pid_value>/curation-policy",
    "frontpage_organizations": "/organizations",
    "search_organizations": "/organizations/search",
    "new_organizations": "/organizations/new",
    "settings_organizations": "/organizations/<pid_value>/settings",
    "requests_organizations": "/organizations/<pid_value>/requests",
    "settings_privileges_organizations": "/organizations/<pid_value>/settings/privileges",
    "settings_submission_policy_organizations": "/organizations/<pid_value>/settings/submission-policy",
    "settings_pages_organizations": "/organizations/<pid_value>/settings/pages",
    "members_organizations": "/organizations/<pid_value>/members",
    "invitations_organizations": "/organizations/<pid_value>/invitations",
    "about_organizations": "/organizations/<pid_value>/about",
    "curation_policy_organizations": "/organizations/<pid_value>/curation-policy",
}

"""Communities ui endpoints."""

COMMUNITIES_FACETS = {
    "type": {
        "facet": facets.type,
        "ui": {
            "field": "type",
        },
    },
    "visibility": {
        "facet": facets.visibility,
        "ui": {
            "field": "visibility",
        },
    },
    "university": {
        "facet": facets.university,
        "ui": {
            "field": "university",
        },
    },
    "gender": {
        "facet": facets.gender,
        "ui": {
            "field": "gender",
        }
    },
    "expert_profile": {
        "facet": facets.expert_profile,
        "ui": {
            "field": "expert_profile",
        }
    },
    "carrer_stage": {
        "facet": facets.career_stage,
        "ui": {
            "field": "carrer_stage",
        }
    },
    "trl_level": {
        "facet": facets.trl_level,
        "ui": {
            "field": "trl_level",
        }
    },
    "areas_of_expertise": {
        "facet": facets.areas_of_expertise,
        "ui": {
            "field": "areas_of_expertise",
        }
    },
    "main_keywords": {
        "facet": facets.main_keywords,
        "ui": {
            "field": "main_keywords",
        }
    },
    "eu_proposal_writer": {
        "facet": facets.eu_proposal_writer,
        "ui": {
            "field": "eu_proposal_writer",
        }
    },
    "eu_project_leader":{
        "facet": facets.eu_project_leader,
        "ui": {
            "field": "eu_project_leader",
        }
    },
    "eu_project_member":{
        "facet": facets.eu_project_member,
        "ui": {
            "field": "eu_project_member",
        }
    },
    "eu_project_evaluator":{
        "facet": facets.eu_project_evaluator,
        "ui": {
            "field": "eu_project_evaluator",
        }
    },
    "knowledge_transfer": {
        "facet": facets.knowledge_transfer,
        "ui": {
            "field": "knowledge_transfer",
        }
    },
    "knowledge_transfer_experience": {
        "facet": facets.knowledge_transfer_experience,
        "ui": {
            "field": "knowledge_transfer_experience",
        }
    },
    "interest_in_joint_research_groups": {
        "facet": facets.interest_in_joint_research_groups,
        "ui": {
            "field": "interest_in_joint_research_groups",
        }
    },
    "coil_participation": {
        "facet": facets.coil_participation,
        "ui": {
            "field": "coil_participation",
        }
    },
    "research_with_us": {
        "facet": facets.research_with_us,
        "ui": {
            "field": "research_with_us",
        }
    }
}
"""Available facets defined for this module."""


COMMUNITIES_SUBCOMMUNITIES_FACETS = COMMUNITIES_FACETS


COMMUNITIES_SORT_OPTIONS = {
    "bestmatch": dict(
        title=_("Best match"),
        fields=["_score"],  # ES defaults to desc on `_score` field
    ),
    "newest": dict(
        title=_("Newest"),
        fields=["-created"],
    ),
    "oldest": dict(
        title=_("Oldest"),
        fields=["created"],
    ),
    "version": dict(
        title=_("Version"),
        fields=["-versions.index"],
    ),
    "updated-desc": dict(
        title=_("Recently updated"),
        fields=["-updated"],
    ),
    "updated-asc": dict(
        title=_("Least recently updated"),
        fields=["updated"],
    ),
    "newestactivity": dict(
        title=_("Newest activity"),
        fields=["-last_activity_at"],
    ),
    "oldestactivity": dict(
        title=_("Oldest activity"),
        fields=["last_activity_at"],
    ),
}
"""Definitions of available record sort options."""


COMMUNITIES_ROLES = [
    dict(
        name="reader",
        title=_("Reader"),
        description=_("Can view restricted records."),
        can_view=True,
    ),
    dict(
        name="curator",
        title=_("Curator"),
        description=_("Can curate records and view restricted records."),
        can_curate=True,
        can_view=True,
    ),
    dict(
        name="manager",
        title=_("Manager"),
        description=_(
            "Can manage members, curate records and view restricted records."
        ),
        can_manage_roles=["manager", "curator", "reader"],
        can_manage=True,
        can_curate=True,
        can_view=True,
    ),
    dict(
        name="owner",
        title=_("Owner"),
        description=_("Full administrative access to the entire community."),
        can_manage_roles=["owner", "manager", "curator", "reader"],
        is_owner=True,
        can_manage=True,
        can_curate=True,
        can_view=True,
    ),
]
"""Community roles."""

COMMUNITIES_SEARCH = {
    "facets": [
        "type",
        "university",
        "gender",
        "expert_profile",
        "carrer_stage",
        "trl_level",
        "areas_of_expertise",
        "main_keywords",
        "eu_proposal_writer",
        "eu_project_leader",
        "eu_project_member",
        "eu_project_evaluator",
        "knowledge_transfer",
        "knowledge_transfer_experience",
        "interest_in_joint_research_groups",
        "coil_participation",
        "research_with_us"
    ],
    "sort": ["bestmatch", "newest", "oldest"],
}
COMMUNITIES_COMMUNITIES_SEARCH = COMMUNITIES_SEARCH

COMMUNITIES_R_AND_I_GROUPS_SEARCH = {
    **COMMUNITIES_SEARCH,
    "facets": [facet for facet in COMMUNITIES_SEARCH["facets"] if facet != "type"],
}
"""R&I groups search: the page filters on their type, so no type facet."""
"""Community search configuration (i.e list of communities)"""

COMMUNITIES_PERSONS_SEARCH = {
    "facets": [
        "university",
        "gender",
        "expert_profile",
        "carrer_stage",
        "trl_level",
        "areas_of_expertise",
        "main_keywords",
        "eu_proposal_writer",
        "eu_project_leader",
        "eu_project_member",
        "eu_project_evaluator",
        "knowledge_transfer",
        "knowledge_transfer_experience",
        "interest_in_joint_research_groups",
        "coil_participation",
        "research_with_us"
    ],
    "sort": ["bestmatch", "newest", "oldest"],
}
"""Person search configuration (i.e list of persons)"""

COMMUNITIES_ORGANIZATIONS_SEARCH = {
    "facets": [],
    "sort": ["bestmatch", "newest", "oldest"],
}
"""Organization search configuration (i.e list of organizations)"""

COMMUNITIES_SEARCH_SORT_BY_VERIFIED = False
"""Sort communities by 'verified' first."""

COMMUNITIES_SUBCOMMUNITIES_SEARCH = {
    "facets": ["type"],
    "sort": ["bestmatch", "newest", "oldest"],
}
"""Community search configuration (i.e list of communities)"""

COMMUNITIES_REQUESTS_SEARCH = {
    "facets": ["type", "status"],
    "sort": ["bestmatch", "newest", "oldest", "newestactivity", "oldestactivity"],
}
"""Community requests search configuration (i.e list of community requests)"""

COMMUNITIES_MEMBERS_SEARCH = {
    "facets": ["role", "visibility"],
    "sort": ["bestmatch", "name", "newest", "oldest"],
}
"""Community members search configuration (i.e list of community members)"""

COMMUNITIES_MEMBERS_SORT_OPTIONS = {
    "bestmatch": dict(
        title=_("Best match"),
        fields=["_score"],  # ES defaults to desc on `_score` field
    ),
    "name": dict(
        title=_("Name"),
        fields=["user.profile.full_name.keyword"],
    ),
    "newest": dict(
        title=_("Newest"),
        fields=["-created"],
    ),
    "oldest": dict(
        title=_("Oldest"),
        fields=["created"],
    ),
}
"""Definitions of available record sort options."""

COMMUNITIES_MEMBERS_FACETS = {
    "role": {
        "facet": facets.role,
        "ui": {
            "field": "role",
        },
    },
    "visibility": {
        "facet": facets.visible,
        "ui": {
            "field": "visible",
        },
    },
}
"""Available facets defined for this module."""

COMMUNITIES_INVITATIONS_SEARCH = {
    "facets": ["type", "status"],
    "sort": ["bestmatch", "name", "newest", "oldest"],
}
"""Community invitations search configuration (i.e list of community invitations)"""

COMMUNITIES_INVITATIONS_SORT_OPTIONS = {
    "bestmatch": dict(
        title=_("Best match"),
        fields=["_score"],  # ES defaults to desc on `_score` field
    ),
    "name": dict(
        title=_("Name"),
        fields=["user.profile.full_name.keyword"],
    ),
    "newest": dict(
        title=_("Newest"),
        fields=["-created"],
    ),
    "oldest": dict(
        title=_("Oldest"),
        fields=["created"],
    ),
}
"""Definitions of available record sort options."""

COMMUNITIES_INVITATIONS_EXPIRES_IN = timedelta(days=30)
"""Default amount of time before an invitation expires."""

COMMUNITIES_MEMBERSHIP_REQUESTS_SEARCH = {
    "facets": ["role", "status"],
    "sort": ["bestmatch", "name", "newest", "oldest"],
}
"""Community membership requests search configuration."""

COMMUNITIES_MEMBERSHIP_REQUESTS_FACETS = {
    "role": {
        "facet": facets.role,
        "ui": {
            "field": "role",
        },
    },
    "status": {
        "facet": facets_for_requests.status,
        "ui": {
            "field": "role",
        },
    },
}
"""Available facets for membership requests."""

COMMUNITIES_MEMBERSHIP_REQUESTS_EXPIRES_IN = timedelta(days=30)
"""Default amount of time before a membership request expires."""

COMMUNITIES_MEMBERSHIP_REQUESTS_DEFAULT_ROLE = "reader"
"""Role assigned to a member who joins via a membership request.

Must be the ``name`` of one of the roles defined in ``COMMUNITIES_ROLES``.
Deployments that customise ``COMMUNITIES_ROLES`` (and therefore may not define a
``reader`` role) can point this at their own lowest-privilege role."""

COMMUNITIES_LOGO_MAX_FILE_SIZE = 10**6
"""Community logo size quota, in bytes."""

COMMUNITIES_NAMESPACES = {}
"""Custom fields namespaces.

.. code-block:: python
    {<namespace>: <uri>, ...}

For example:

.. code-block:: python
    {
        "cern": "https://cern.ch/terms",
        "dwc": "http://rs.tdwg.org/dwc/terms/"
    }

"""

COMMUNITIES_CUSTOM_FIELDS = []
"""Communities custom fields definition.

Of the shape:

.. code-block:: python

    [
        <custom-field-class-type(name='field')>,
        # ...
        <custom-field-class-type(name='fieldN')>'
    ]

For example:

.. code-block:: python

    [
        TextCF(name="experiment"),
        ...
    ]
"""

COMMUNITIES_CUSTOM_FIELDS_UI = []
"""Communities custom fields UI configuration.

Of the shape:

.. code-block:: python

    [{
        section: <section_name>,
        fields: [
            {
                field: "path-to-field",  # this should be validated against the defined fields in `RDM_CUSTOM_FIELDS`
                ui_widget: "<ui-widget-name>",  # predefined or user defined ui widget
                props: {
                    label:"<ui-label-to-display>",
                    placeholder:"<placeholder-passed-to-widget>",
                    icon:"<icon-passed-to-widget>",
                    description:"<description-passed-to-widget>",
                }
            },
        ],

        # ...
    }]

For example:

.. code-block:: python

    [{
        "section": "CERN Experiment"
        "fields" : [{
            field: "experiment",  # this should be validated against the defined fields in `RDM_CUSTOM_FIELDS`
            ui_widget: "CustomTextField",  # user defined widget in my-site
            props: {
                label: "Experiment",
                placeholder: "Type an experiment...",
                icon: "pencil",
                description: "You should fill this field with one of the experiments e.g LHC, ATLAS etc.",
            }
        },
        ...
    }]
"""

# Preview: Feature flag for invenio-app-rdm v11
COMMUNITIES_ADMINISTRATION_DISABLED = False

COMMUNITIES_ALLOW_RESTRICTED = True

# Cache duration
# 60 seconds * 60 (1 hour) * 24 (1 day)
COMMUNITIES_IDENTITIES_CACHE_TIME = 60 * 60 * 24

# Redis URL Cache for identities
COMMUNITIES_IDENTITIES_CACHE_REDIS_URL = "redis://localhost:6379/4"

# Cache handler
COMMUNITIES_IDENTITIES_CACHE_HANDLER = (
    "invenio_communities.cache.redis:IdentityRedisCache"
)

COMMUNITIES_OAI_SETS_PREFIX = "community-"

COMMUNITIES_ALWAYS_SHOW_CREATE_LINK = False
"""Controls visibility of 'New Community' btn based on user's permission when set to True."""
COMMUNITIES_SHOW_TYPES_LINK = False
"""Controls visibility of community types in menu when set to True."""
COMMUNITIES_SHOW_SPECIFIC_TYPES = True

COMMUNITIES_HOME_REDIRECT_BY_TYPE = {
    "person": "invenio_communities.persons_profile",
    "organization": "invenio_app_rdm_communities.organizations_detail",
    "r&i-group": "invenio_communities.communities_about",
}
"""Page a non-themed community's home (/communities/<slug>) opens, by type id.

Types not listed open their records. A home URL with query parameters is a
records search: it always opens the records.
"""

COMMUNITIES_ALLOW_MEMBERSHIP_REQUESTS = False
"""Feature flag for membership request."""

COMMUNITIES_DEFAULT_RECORD_SUBMISSION_POLICY = RecordSubmissionPolicyEnum.OPEN
"""Default value of record submission policy community access setting."""

COMMUNITIES_COLLECTIONS_ENABLED = False
"""Feature flag to enable/disable collections feature."""
