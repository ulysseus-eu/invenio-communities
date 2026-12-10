/*
 * SPDX-FileCopyrightText: 2023 CERN.
 * SPDX-License-Identifier: MIT
 */

import React from "react";
import PropTypes from "prop-types";

import { CommunityItemComputer } from "./CommunityItemComputer";
import { CommunityItemMobile } from "./CommunityItemMobile";
import { pageCommunityTypeId } from "../utils";

// Ulysseus: a person shows their institution (name, and its picture when they have
// no logo). Only present when the viewer may read the profile: the API leaves the
// profile empty otherwise. Copy of ULYSSEUS_INSTITUTIONS_DATA (open-science-repo
// site/.../config/metadata.py, also behind COMMUNITIES_PERSON_INSTITUTION_LOGOS):
// keep both in step.
const INSTITUTIONS = {
  USE: {
    name: "University of Seville (USE)",
    logo: "/static/images/frontpage/logo-institution/institution-sevilla.svg",
  },
  UNIGE: {
    name: "University of Genoa (UniGe)",
    logo: "/static/images/frontpage/logo-institution/institution-genoa.svg",
  },
  UNICA: {
    name: "Université Côte d’Azur (UniCA)",
    logo: "/static/images/frontpage/logo-institution/institution-unica.svg",
  },
  TUKE: {
    name: "Technical University of Košice (TUKE)",
    logo: "/static/images/frontpage/logo-institution/institution-kosice.svg",
  },
  MCI: {
    name: "Management Centre Innsbruck (MCI)",
    logo: "/static/images/frontpage/logo-institution/institution-mci.svg",
  },
  HH: {
    name: "Haaga-Helia University of Applied Sciences (HH)",
    logo: "/static/images/frontpage/logo-institution/institution-haaga-helia.svg",
  },
  UM: {
    name: "University of Münster (UM)",
    logo: "/static/images/frontpage/logo-institution/institution-unims.svg",
  },
  UCG: {
    name: "University of Montenegro (UCG)",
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
  return (
    <>
      <CommunityItemComputer
        result={result}
        fallbackLogo={institution?.logo}
        university={institution?.name}
        hideType={hideType}
      />
      <CommunityItemMobile
        result={result}
        fallbackLogo={institution?.logo}
        university={institution?.name}
        hideType={hideType}
      />
    </>
  );
}

CommunityItem.propTypes = {
  result: PropTypes.object.isRequired,
};
