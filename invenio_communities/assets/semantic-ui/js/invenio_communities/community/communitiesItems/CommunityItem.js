/*
 * SPDX-FileCopyrightText: 2023 CERN.
 * SPDX-License-Identifier: MIT
 */

import React from "react";
import PropTypes from "prop-types";

import { CommunityItemComputer } from "./CommunityItemComputer";
import { CommunityItemMobile } from "./CommunityItemMobile";

// Ulysseus: a person without a logo shows the static picture of their institution.
// Copy of COMMUNITIES_PERSON_INSTITUTION_LOGOS (open-science-repo invenio.cfg): keep both in step.
const INSTITUTION_LOGOS = {
  USE: "/static/images/frontpage/logo-institution/institution-sevilla.svg",
  UNIGE: "/static/images/frontpage/logo-institution/institution-genoa.svg",
  UNICA: "/static/images/frontpage/logo-institution/institution-unica.svg",
  TUKE: "/static/images/frontpage/logo-institution/institution-kosice.svg",
  MCI: "/static/images/frontpage/logo-institution/institution-mci.svg",
  HH: "/static/images/frontpage/logo-institution/institution-haaga-helia.svg",
  UM: "/static/images/frontpage/logo-institution/institution-unims.svg",
  UCG: "/static/images/frontpage/logo-institution/institution-montenegro.svg",
};

export function CommunityItem({ result }) {
  const fallbackLogo =
    result.metadata?.type?.id === "person"
      ? INSTITUTION_LOGOS[result.user_profile?.profile?.university]
      : undefined;
  return (
    <>
      <CommunityItemComputer result={result} fallbackLogo={fallbackLogo} />
      <CommunityItemMobile result={result} fallbackLogo={fallbackLogo} />
    </>
  );
}

CommunityItem.propTypes = {
  result: PropTypes.object.isRequired,
};
