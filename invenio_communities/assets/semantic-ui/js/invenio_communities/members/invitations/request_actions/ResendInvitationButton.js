/*
 * SPDX-FileCopyrightText: 2026 Ulysseus European University.
 * SPDX-License-Identifier: MIT
 */

import { i18next } from "@translations/invenio_communities/i18next";
import PropTypes from "prop-types";
import { Component } from "react";
import { withCancel } from "react-invenio-forms";
import Overridable from "react-overridable";
import { Button } from "semantic-ui-react";

import { errorSerializer } from "../../../api/serializers";
import { ErrorPopup } from "../../components/ErrorPopup";

/**
 * Sends an invitation again: an open one is resent (new expiry date, new
 * notification), an expired one becomes a new invitation with the same role.
 */
export class ResendInvitationButton extends Component {
  constructor(props) {
    super(props);
    this.state = { loading: false, error: undefined };
  }

  componentWillUnmount() {
    this.cancellableAction && this.cancellableAction.cancel();
  }

  handleClick = async () => {
    const { invitation, action, successCallback } = this.props;
    this.setState({ loading: true, error: undefined });
    this.cancellableAction = withCancel(action(invitation));
    try {
      const response = await this.cancellableAction.promise;
      this.setState({ loading: false });
      successCallback(response);
    } catch (error) {
      if (error === "UNMOUNTED") return;
      this.setState({ loading: false, error: errorSerializer(error) });
    }
  };

  render() {
    const { invitation } = this.props;
    const { loading, error } = this.state;
    const expired = invitation.request.status === "expired";
    const label = expired ? i18next.t("Invite again") : i18next.t("Resend");
    return (
      <Overridable
        id="InvenioCommunities.ResendInvitationButton.layout"
        invitation={invitation}
        loading={loading}
        error={error}
        onClick={this.handleClick}
      >
        <>
          {error && <ErrorPopup error={error} />}
          <Button
            size="medium"
            icon={expired ? "redo" : "paper plane outline"}
            labelPosition="left"
            content={label}
            loading={loading}
            disabled={loading}
            onClick={this.handleClick}
            title={
              expired
                ? i18next.t("Send a new invitation, with the same role")
                : i18next.t("Send the invitation again, with a new expiry date")
            }
          />
        </>
      </Overridable>
    );
  }
}

ResendInvitationButton.propTypes = {
  invitation: PropTypes.object.isRequired,
  action: PropTypes.func.isRequired,
  successCallback: PropTypes.func.isRequired,
};
