/**
 * Class to handle community types, like CommunityType in utils.py.
 *
 * The static values are the type ids stored in metadata.type.id: compare data
 * with them. "Expert" is the Ulysseus branding of "person": it is only a
 * display name, given by getLabel() and the other label methods; "expert" is
 * still accepted as input. getSingular/getPlural/getApi are for ids, routes
 * and APIs, never for text shown to users.
 */
export class CommunityType {
    static community = "community";
    static person = "person";
    static expert = "expert";
    static organization = "organization";
    static rAndIGroup = "r&i-group";
    singulars = {
        person: CommunityType.person,
        expert: CommunityType.person,
        organization: CommunityType.organization,
        community: CommunityType.community,
    };
    // Names shown to users, by type id (from metadata.type.id or the page).
    // R&I groups are plain communities for the API and routes, so they only
    // appear here; other vocabulary types (project, topic, event) show as
    // "community".
    labels = {
        person: ["expert", "experts"],
        expert: ["expert", "experts"],
        organization: ["organization", "organizations"],
        community: ["community", "communities"],
        [CommunityType.rAndIGroup]: ["R&I group", "R&I groups"],
    };
    plurals = {
        person: "persons",
        expert: "persons",
        community: "communities",
        organization: "organizations",
    };
    apis = {
        person: "persons",
        expert: "persons",
        community: "communities",
        organization: "organizations",
    };

    constructor(iType = CommunityType.community) {
        this.communityType = this.singulars[iType] ?? CommunityType.community;
        this.labelType = Object.prototype.hasOwnProperty.call(this.labels, iType)
            ? iType
            : CommunityType.community;
    }

    /** Display name, e.g. "expert", "R&I group" (lowercase except acronyms). */
    getLabel() {
        return this.labels[this.labelType][0];
    }

    getPluralLabel() {
        return this.labels[this.labelType][1];
    }

    getLabelCapitalized() {
        return upperFirstLetter(this.getLabel());
    }

    getPluralLabelCapitalized() {
        return upperFirstLetter(this.getPluralLabel());
    }

    getSingular() {
        if (
            Object.prototype.hasOwnProperty.call(
                this.singulars,
                this.communityType,
            )
        ) {
            return this.singulars[this.communityType];
        } else {
            return this.singulars[CommunityType.community];
        }
    }

    getPlural() {
        if (
            Object.prototype.hasOwnProperty.call(
                this.plurals,
                this.communityType,
            )
        ) {
            return this.plurals[this.communityType];
        } else {
            return this.plurals[CommunityType.community];
        }
        }

    getApi() {
        if (
            Object.prototype.hasOwnProperty.call(
                this.apis,
                this.communityType,
            )
        ) {
            return this.apis[this.communityType];
        } else {
            return this.apis[CommunityType.community];
        }
    }

    getListSingular() {
        return [...new Set(Object.values(this.singulars))];
    }

    getSingularCapitalized() {
        return capitalizeFirstLetter(this.getSingular());
    }

    getPluralCapitalized() {
        return capitalizeFirstLetter(this.getPlural());
    }
}

/**
 * Upper-case the first letter, keep the rest as is ("R&I group" stays intact)
 */
export function upperFirstLetter(iString) {
  return iString ? iString.charAt(0).toUpperCase() + iString.slice(1) : "";
}

/**
 * Capitalize first letter of string
 */
export function capitalizeFirstLetter(iString) {
  if (iString?.length > 1) {
    return iString.charAt(0).toUpperCase() + iString.slice(1).toLowerCase();
  }
  else {
    return iString? iString.toUpperCase(): "";
  }
}

/**
 * CommunityType of the community a page shows, read from the
 * data-community-type attribute its template sets (the type id).
 * Falls back to "community" when the page sets none.
 */
export function pageCommunityType() {
  return new CommunityType(pageCommunityTypeId());
}

/**
 * Raw type id of the page (e.g. "r&i-group" on the R&I groups search), or
 * undefined when the page sets none.
 */
export function rAndIGroupLabels() {
  // Ulysseus: labels of the R&I group clusters and types, by stored value, as the search
  // page gives them (search.html, from ULYSSEUS_RIG_CLUSTERS and ULYSSEUS_RIG_TYPES).
  const element = document.querySelector("[data-r-and-i-group-labels]");
  try {
    return JSON.parse(element?.dataset.rAndIGroupLabels || "{}");
  } catch {
    return {};
  }
}

export function pageCommunityTypeId() {
  const element = document.querySelector("[data-community-type]");
  return element?.dataset.communityType || undefined;
}
