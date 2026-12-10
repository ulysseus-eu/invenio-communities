/*
 * SPDX-FileCopyrightText: 2016-2021 CERN.
 * SPDX-FileCopyrightText: 2023 Northwestern University.
 * SPDX-License-Identifier: MIT
 */

import React from "react";
import ReactDOM from "react-dom";
import { i18next } from "@translations/invenio_communities/i18next";

import CommunitiesCardGroup from "./CommunitiesCardGroup";
import {CommunityType} from "./utils";

const userCommunitiesContainer = document.getElementById("user-communities");
const userOrganizationsContainer = document.getElementById("user-organizations");
const userPersonsContainer = document.getElementById("user-persons");
const newCommunitiesContainer = document.getElementById("new-communities");
const newOrganizationsContainer = document.getElementById("new-organizations");
const newPersonsContainer = document.getElementById("new-persons");

if (userCommunitiesContainer) {
  const communityTypeUserCommunities = new CommunityType(userCommunitiesContainer.dataset.communityType);
  ReactDOM.render(
    <CommunitiesCardGroup
      fetchDataUrl={["/api/user/", communityTypeUserCommunities.getApi(), "?q=&sort=newest&page=1&size=1"].join("")}
      emptyMessage={i18next.t("You are not a member of any {{- type}}.", { type: communityTypeUserCommunities.getLabel() })}
      defaultLogo="/static/images/square-placeholder.png"
      itemsPerRow={1}
    />,
    userCommunitiesContainer
  );
}

if (userOrganizationsContainer) {
  const communityTypeUserCommunities = new CommunityType(userOrganizationsContainer.dataset.communityType);
  ReactDOM.render(
    <CommunitiesCardGroup
      fetchDataUrl={["/api/user/", communityTypeUserCommunities.getApi(), "?q=&sort=newest&page=1&size=1"].join("")}
      emptyMessage={i18next.t("You are not a member of any {{- type}}.", { type: communityTypeUserCommunities.getLabel() })}
      defaultLogo="/static/images/square-placeholder.png"
      itemsPerRow={1}
    />,
    userOrganizationsContainer
  );
}

if (userPersonsContainer) {
  const communityTypeUserCommunities = new CommunityType(userPersonsContainer.dataset.communityType);
  ReactDOM.render(
    <CommunitiesCardGroup
      fetchDataUrl={["/api/user/", communityTypeUserCommunities.getApi(), "?q=&sort=newest&page=1&size=1"].join("")}
      emptyMessage={i18next.t("You are not a member of any {{- type}}.", { type: communityTypeUserCommunities.getLabel() })}
      defaultLogo="/static/images/square-placeholder.png"
      itemsPerRow={1}
    />,
    userPersonsContainer
  );
}

if (newCommunitiesContainer) {
  const communityTypeNewCommunities = new CommunityType(newCommunitiesContainer.dataset.communityType);
  ReactDOM.render(
    <CommunitiesCardGroup
      fetchDataUrl={"/api/"+communityTypeNewCommunities.getApi()+"?q=&sort=newest&page=1&size=1"}
      emptyMessage={i18next.t("There are no new {{- types}}.", { types: communityTypeNewCommunities.getPluralLabel() })}
      defaultLogo="/static/images/square-placeholder.png"
      itemsPerRow={1}
    />,
    newCommunitiesContainer
  );
}

if (newOrganizationsContainer) {
  const communityTypeNewCommunities = new CommunityType(newOrganizationsContainer.dataset.communityType);
  ReactDOM.render(
    <CommunitiesCardGroup
      fetchDataUrl={"/api/"+communityTypeNewCommunities.getApi()+"?q=&sort=newest&page=1&size=1"}
      emptyMessage={i18next.t("There are no new {{- types}}.", { types: communityTypeNewCommunities.getPluralLabel() })}
      defaultLogo="/static/images/square-placeholder.png"
      itemsPerRow={1}
    />,
    newOrganizationsContainer
  );
}

if (newPersonsContainer) {
  const communityTypeNewCommunities = new CommunityType(newPersonsContainer.dataset.communityType);
  ReactDOM.render(
    <CommunitiesCardGroup
      fetchDataUrl={"/api/"+communityTypeNewCommunities.getApi()+"?q=&sort=newest&page=1&size=1"}
      emptyMessage={i18next.t("There are no new {{- types}}.", { types: communityTypeNewCommunities.getPluralLabel() })}
      defaultLogo="/static/images/square-placeholder.png"
      itemsPerRow={1}
    />,
    newPersonsContainer
  );
}

