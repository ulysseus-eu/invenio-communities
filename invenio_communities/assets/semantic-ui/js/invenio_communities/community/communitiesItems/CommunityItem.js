/*
 * SPDX-FileCopyrightText: 2023 CERN.
 * SPDX-License-Identifier: MIT
 */

import React from "react";
import PropTypes from "prop-types";

import { CommunityItemComputer } from "./CommunityItemComputer";
import { CommunityItemMobile } from "./CommunityItemMobile";
import { CommunityType, pageCommunityTypeId, rAndIGroupLabels } from "../utils";

// Ulysseus: a person shows their institution (name, and its picture when they have
// no logo). Only present when the viewer may read the profile: the API leaves the
// profile empty otherwise. Copy of ULYSSEUS_INSTITUTIONS_DATA (open-science-repo
// site/.../config/metadata.py, also behind COMMUNITIES_PERSON_INSTITUTION_LOGOS):
// keep both in step.
const INSTITUTIONS = {
  USE: {
    name: "Universidad de Sevilla",
    logo: "/static/images/frontpage/logo-institution/institution-sevilla.svg",
  },
  UNIGE: {
    name: "Università di Genova",
    logo: "/static/images/frontpage/logo-institution/institution-genoa.svg",
  },
  UNICA: {
    name: "Université Côte d’Azur",
    logo: "/static/images/frontpage/logo-institution/institution-unica.svg",
  },
  TUKE: {
    name: "Technical University of Košice",
    logo: "/static/images/frontpage/logo-institution/institution-kosice.svg",
  },
  MCI: {
    name: "MCI | The Entrepreneurial School",
    logo: "/static/images/frontpage/logo-institution/institution-mci.svg",
  },
  HH: {
    name: "Haaga-Helia University of Applied Sciences",
    logo: "/static/images/frontpage/logo-institution/institution-haaga-helia.svg",
  },
  UM: {
    name: "Universität Münster",
    logo: "/static/images/frontpage/logo-institution/institution-unims.svg",
  },
  UCG: {
    name: "University of Montenegro",
    logo: "/static/images/frontpage/logo-institution/institution-montenegro.svg",
  },
};

export function CommunityItem({ result }) {
  // A page listing one type (e.g. the R&I groups search) does not repeat it on
  // each item; the communities search shows every item's type.
  const hideType =
    !!result.metadata?.type?.id && result.metadata.type.id === pageCommunityTypeId();
  const institution =
    result.metadata?.type?.id === "person"
      ? INSTITUTIONS[result.user_profile?.profile?.university]
      : undefined;
  // Ulysseus: an R&I group shows its acronym (unless its title already holds it), type
  // and thematic cluster (custom fields)
  let group;
  if (result.metadata?.type?.id === CommunityType.rAndIGroup) {
    const fields = result.custom_fields || {};
    const labels = rAndIGroupLabels();
    const cluster = fields["ulysseus:rig_cluster"];
    const type = fields["ulysseus:rig_type"];
    const acronym = (fields["ulysseus:rig_acronym"] || "").trim();
    const title = (result.metadata?.title || "").toLowerCase();
    group = {
      acronym: acronym && !title.includes(acronym.toLowerCase()) ? acronym : undefined,
      cluster: cluster ? labels.clusters?.[cluster] || cluster : undefined,
      type: type ? labels.types?.[type] || type : undefined,
    };
  }
  return (
    <>
      <CommunityItemComputer
        result={result}
        fallbackLogo={institution?.logo}
        university={institution?.name}
        group={group}
        hideType={hideType}
      />
      <CommunityItemMobile
        result={result}
        fallbackLogo={institution?.logo}
        university={institution?.name}
        group={group}
        hideType={hideType}
      />
    </>
  );
}

CommunityItem.propTypes = {
  result: PropTypes.object.isRequired,
};
