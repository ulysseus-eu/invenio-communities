# SPDX-FileCopyrightText: 2022-2024 CERN.
# SPDX-FileCopyrightText: 2023 Graz University of Technology.
# SPDX-License-Identifier: MIT

"""Facet definitions."""

import re
import unicodedata

from flask import current_app
from invenio_i18n import lazy_gettext as _
from invenio_records_resources.services.records.facets import TermsFacet


def _alphabetical_key(label):
    """Natural, case and accent insensitive sort key: "TRL2" < "TRL10", "É" ~ "E"."""
    text = unicodedata.normalize("NFKD", str(label))
    text = "".join(c for c in text if not unicodedata.combining(c)).casefold()
    return [(0, int(part)) if part.isdigit() else (1, part) for part in re.split(r"(\d+)", text)]


class AlphabeticalTermsFacet(TermsFacet):
    """Terms facet whose values are listed alphabetically, by displayed label.

    The search engine only sorts by count or by key: the buckets are reordered here.
    ``first``: keys listed before the others (e.g. "true", so Yes comes before No).
    ``last``: keys listed after the others, such as default options ("Not shared");
    an empty value always comes last.
    """

    def __init__(self, first=(), last=(), **kwargs):
        """Initialize the facet."""
        self._first = list(first)
        self._last = list(last)
        super().__init__(**kwargs)

    def _sort_key(self, bucket):
        key = bucket["key"]
        if key in self._first:
            group, rank = 0, self._first.index(key)
        elif key == "":
            group, rank = 3, 0
        elif key in self._last:
            group, rank = 2, self._last.index(key)
        else:
            group, rank = 1, 0
        return (group, rank, _alphabetical_key(bucket["label"]))

    def get_labelled_values(self, data, filter_values):
        """Labelled buckets, sorted on their label."""
        values = super().get_labelled_values(data, filter_values)
        values["buckets"] = sorted(values["buckets"], key=self._sort_key)
        return values


type = AlphabeticalTermsFacet(
    field="metadata.type.id",
    label=_("Type"),
    value_labels={
        "organization": _("Organization"),
        "event": _("Event"),
        "topic": _("Topic"),
        "project": _("Project"),
        "person": _("Expert"),
        "r&i-group": _("R&I group"),
    },
)

visibility = AlphabeticalTermsFacet(
    field="access.visibility",
    label=_("Visibility"),
    value_labels={
        "public": _("Public"),
        "restricted": _("Restricted"),
    },
)

def _university_names(keys):
    """Full names of the university codes (COMMUNITIES_PERSON_INSTITUTION_NAMES)."""
    names = current_app.config.get("COMMUNITIES_PERSON_INSTITUTION_NAMES", {})
    return {key: names.get(key, key) for key in keys}


class UniversityTermsFacet(TermsFacet):
    """University facet in the partners' order (COMMUNITIES_PERSON_INSTITUTION_ORDER).

    The search engine only sorts by count or by key: the buckets are reordered here.
    Codes missing from the order (or empty) come after, in their count order.
    """

    def get_labelled_values(self, data, filter_values):
        """Labelled buckets, in the configured order."""
        values = super().get_labelled_values(data, filter_values)
        order = current_app.config.get("COMMUNITIES_PERSON_INSTITUTION_ORDER", [])
        rank = {code: index for index, code in enumerate(order)}
        # sorted() is stable: unranked buckets keep the search engine's order
        values["buckets"] = sorted(
            values["buckets"], key=lambda bucket: rank.get(bucket["key"], len(rank))
        )
        return values


university = UniversityTermsFacet(
    field="user_profile.profile.university.keyword",
    label="University",
    value_labels=_university_names,
)

main_keywords = AlphabeticalTermsFacet(
    field="user_profile.profile.main_keywords.keyword",
    label="Main Keywords",
    value_labels=lambda keys: {k: k.capitalize() for k in keys}
)

areas_of_expertise = AlphabeticalTermsFacet(
    field="user_profile.profile.areas_of_expertise.keyword",
    label="Areas of expertise",
    value_labels=lambda keys: {k: k.capitalize() for k in keys}
)

gender = AlphabeticalTermsFacet(
    field="user_profile.profile.gender.keyword",
    label="Gender",
    value_labels={
        "m": _("Male"),
        "f": _("Female"),
        "nb": _("Non binary"),
        "nts": _("Not shared"),
    },
    last=("nts",),
)

expert_profile = AlphabeticalTermsFacet(
    field="user_profile.profile.expert_profile.keyword",
    label="Type of expert",
    value_labels={
        "teacher_lecturer": _("Teacher or Lecturer"),
        "researcher": _("Researcher"),
        "ulysseus_staff": _("Ulysseus staff"),
        "ulysseus_associated_partner": _("Ulysseus Associated Partner"),
        "other_stakeholders": _("Other Stakeholders"),
    },
    last=("other_stakeholders",),
)


career_stage = AlphabeticalTermsFacet(
    field="user_profile.profile.career_stage.keyword",
    label="Career Stage",
    value_labels={
        "r1": _("R1 - First Stage Researcher"),
        "r2": _("R2 - Recognised Researcher"),
        "r3": _("R3 - Established Researcher"),
        "r4": _("R4 - Leading Researcher"),
        "na": _("Not available"),
    },
    last=("na",),
)

trl_level = AlphabeticalTermsFacet(
    field="user_profile.profile.trl_level.keyword",
    label=_("TRL level"),
    value_labels={
        "trl_1": _("TRL1 - Basic principles observed"),
        "trl_2": _("TRL2 - Technology concept formulated"),
        "trl_3": _("TRL3 - Experimental proof of concept"),
        "trl_4": _("TRL4 - Technology validated in lab"),
        "trl_5": _("TRL5 - Technology validated in relevant environment"),
        "trl_6": _("TRL6 - Technology demonstrated in relevant environment"),
        "trl_7": _("TRL7 - System prototype demonstration"),
        "trl_8": _("TRL8 - System complete and qualified"),
        "trl_9": _("TRL9 - Actual system proven in operational environment"),
    },
)

yes_no_value_labels = {"false": _('No'), "true": _('Yes')}
yes_first = ("true",)
eu_proposal_writer = AlphabeticalTermsFacet(
                field='user_profile.profile.eu_proposal_writer',
                label=_('Experience in writing proposal'),
                value_labels=yes_no_value_labels,
                first=yes_first,
            )

eu_project_leader = AlphabeticalTermsFacet(
                field='user_profile.profile.eu_project_leader',
                label=_('Experience in leading granted projects'),
                value_labels=yes_no_value_labels,
                first=yes_first,
            )

eu_project_member = AlphabeticalTermsFacet(
                field='user_profile.profile.eu_project_member',
                label=_('Experience as partners in granted projects'),
                value_labels=yes_no_value_labels,
                first=yes_first,
            )

knowledge_transfer = AlphabeticalTermsFacet(
                field='user_profile.profile.knowledge_transfer',
                label=_('Experience in Knowledge Transfer'),
                value_labels=yes_no_value_labels,
                first=yes_first,
            )

knowledge_transfer_experience = AlphabeticalTermsFacet(
    field='user_profile.profile.knowledge_transfer_experience.keyword',
    label=_('Type of knowledge transfer experience'),
)

interest_in_joint_research_groups = AlphabeticalTermsFacet(
                field='user_profile.profile.interest_in_joint_research_groups',
                label=_('Interest in Joint Research Groups'),
                value_labels=yes_no_value_labels,
                first=yes_first,
            )

coil_participation = AlphabeticalTermsFacet(
                field='user_profile.profile.coil_participation',
                label=_('COIL participation'),
                value_labels=yes_no_value_labels,
                first=yes_first,
            )

research_with_us = AlphabeticalTermsFacet(
                field='user_profile.profile.research_with_us',
                label=_('Research with US'),
                value_labels=yes_no_value_labels,
                first=yes_first,
            )

eu_project_evaluator = AlphabeticalTermsFacet(
                field='user_profile.profile.eu_project_evaluator',
                label=_('Evaluator of EU projects?'),
                value_labels=yes_no_value_labels,
                first=yes_first,
            )

role = TermsFacet(
    field="role",
    label=_("Visibility"),
    value_labels={
        "owner": _("Owner"),
        "reader": _("Reader"),
        "manager": _("Manager"),
        "curator": _("Curator"),
    },
)

visible = TermsFacet(
    field="visible",
    label=_("Visibility"),
    value_labels={
        "hidden": _("Hidden"),
        "restricted": _("Restricted"),
    },
)
