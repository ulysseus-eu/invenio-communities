/*
 * SPDX-FileCopyrightText: 2022-2024 CERN.
 * SPDX-FileCopyrightText: 2024 KTH Royal Institute of Technology.
 * SPDX-License-Identifier: MIT
 */

import {i18next} from "@translations/invenio_communities/i18next";
import {CommunityTypeLabel} from "../labels";
import {RestrictedLabel} from "../labels";
import React from "react";
import {Image} from "react-invenio-forms";
import {Button, Grid, Icon, Popup, Header, Label} from "semantic-ui-react";
import PropTypes from "prop-types";
import OrganizationsList from "../../organizations/OrganizationsList";
import { capitalizeFirstLetter } from "../utils";
import { CommunityType } from "../utils";

export const CommunityItemComputer = ({ result, fallbackLogo, university, group, hideType }) => {
  // Persons show their university instead of their type ("Person"); hideType: the
  // page lists only this type (R&I groups search)
  const isPerson = result.metadata?.type?.id === CommunityType.person;
  const communityType = isPerson || hideType ? undefined : result.ui?.type?.title_l10n;
  const canUpdate = result.ui?.permissions?.can_update;
  let resultHref = result.links.self_html;
  const typeLabel = new CommunityType(result.metadata.type?.id).getLabel();
  const mainKeywords = result.user_profile?.profile?.main_keywords ? result.user_profile.profile.main_keywords : [];

  return (
    <Grid className="computer tablet only item community-item">
      <Grid.Column
        tablet={(canUpdate && 13) || 16}
        computer={13}
        verticalAlign="middle"
        className="pl-0"
      >
        <div className="flex align-items-center">
          <Image
            wrapped
            src={result.links.logo}
            fallbackSrc={fallbackLogo}
            size="tiny"
            className="community-image rel-mr-2"
            alt=""
          />
          <div>
            {result.access.visibility === "restricted" && (
              <div className="rel-mb-1">
                <RestrictedLabel access={result.access.visibility}/>
              </div>
            )}
            <Header as="a" className="ui medium header" href={resultHref}>
              {result.metadata.title}
              {/* Show the icon for subcommunities */}
              {result.parent && (
                <p className="ml-5 display-inline-block">
                  <Popup
                    content={i18next.t("Verified {{- type}}", { type: typeLabel })}
                    trigger={
                      <Icon size="small" color="green" name="check circle outline"/>
                    }
                    position="top center"
                  />
                </p>
              )}
            </Header>
            {group?.acronym && (
              <p className="text size small mt-5 mb-0">
                <strong>{group.acronym}</strong>
              </p>
            )}
            {result.metadata.description && (
              <p className="truncate-lines-1 text size small text-muted mt-5">
                {result.metadata.description}
              </p>
            )}
            {result.parent && (
              <div className="sub header">
                {i18next.t("Part of")}{" "}
                <a href={`/communities/${result.parent.slug}`}>
                  {result.parent.metadata.title}
                </a>
              </div>
            )}

            {(communityType ||
              university ||
              group?.type ||
              group?.cluster ||
              result.metadata.website ||
              result.metadata.organizations) && (
              <div className="flex align-items-center wrap mt-5 text size small text-muted">
                {communityType && (
                  <CommunityTypeLabel transparent type={communityType}/>
                )}

                {group?.type && (
                  <div className="rel-mr-1">
                    <Icon name="users" />
                    {group.type}
                  </div>
                )}

                {group?.cluster && (
                  <div className="rel-mr-1">
                    <Icon name="sitemap" />
                    {group.cluster}
                  </div>
                )}

                {university && (
                  <div className="rel-mr-1">
                    <Icon name="university"/>
                    {university}
                  </div>
                )}

                {result.metadata.website && (
                  <div className="rel-mr-1">
                    <Icon name="linkify"/>
                    <a
                      href={result.metadata.website}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="text-muted"
                    >
                      {result.metadata.website}
                    </a>
                  </div>
                )}

                {result.metadata.organizations && (
                  <OrganizationsList organizations={result.metadata.organizations}/>
                )}
              </div>
            )}
            {mainKeywords.length > 0 && (
              <>
                <div style={{display: "flex", paddingTop: "1rem", flexWrap: "wrap", gap: "1rem"}}>
                  {mainKeywords?.map((userExpertiseKeyword) => (
                    <Label
                      key={userExpertiseKeyword}>{capitalizeFirstLetter(userExpertiseKeyword)}</Label>
                  ))}
                </div>
              </>
            )}
          </div>
        </div>
      </Grid.Column>

      {canUpdate && (
        <Grid.Column width={3} textAlign="right" className="pr-0">
          <div>
            <Button
              compact
              size="small"
              href={result.links.settings_html}
              className="mt-0 mr-0"
              labelPosition="left"
              icon="edit"
              content={i18next.t("Edit")}
            />
          </div>
        </Grid.Column>
      )}
    </Grid>
  );
};

CommunityItemComputer.propTypes = {
  fallbackLogo: PropTypes.string,
  university: PropTypes.string,
  group: PropTypes.shape({
    acronym: PropTypes.string,
    type: PropTypes.string,
    cluster: PropTypes.string,
  }),
  hideType: PropTypes.bool,
  result: PropTypes.object.isRequired,
};
