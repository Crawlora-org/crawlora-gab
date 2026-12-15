import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class GabClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-gab-js/0.1.0" });
    this["account"] = (...args) => this.request("gab-account", ...args);
    this["accountFeed"] = (...args) => this.request("gab-account-feed", ...args);
    this["accountLookup"] = (...args) => this.request("gab-account-lookup", ...args);
    this["accountStatuses"] = (...args) => this.request("gab-account-statuses", ...args);
    this["business"] = (...args) => this.request("gab-business", ...args);
    this["businessBrowse"] = (...args) => this.request("gab-business-browse", ...args);
    this["businessCategories"] = (...args) => this.request("gab-business-categories", ...args);
    this["businessSearch"] = (...args) => this.request("gab-business-search", ...args);
    this["customEmojis"] = (...args) => this.request("gab-custom-emojis", ...args);
    this["explore"] = (...args) => this.request("gab-explore", ...args);
    this["group"] = (...args) => this.request("gab-group", ...args);
    this["groupCategories"] = (...args) => this.request("gab-group-categories", ...args);
    this["groupPins"] = (...args) => this.request("gab-group-pins", ...args);
    this["groupTimeline"] = (...args) => this.request("gab-group-timeline", ...args);
    this["groupsFeatured"] = (...args) => this.request("gab-groups-featured", ...args);
    this["marketplaceAttributes"] = (...args) => this.request("gab-marketplace-attributes", ...args);
    this["marketplaceBrowse"] = (...args) => this.request("gab-marketplace-browse", ...args);
    this["marketplaceCategories"] = (...args) => this.request("gab-marketplace-categories", ...args);
    this["marketplaceListing"] = (...args) => this.request("gab-marketplace-listing", ...args);
    this["marketplaceSearch"] = (...args) => this.request("gab-marketplace-search", ...args);
    this["popular"] = (...args) => this.request("gab-popular", ...args);
    this["search"] = (...args) => this.request("gab-search", ...args);
    this["status"] = (...args) => this.request("gab-status", ...args);
    this["statusComments"] = (...args) => this.request("gab-status-comments", ...args);
    this["statusContext"] = (...args) => this.request("gab-status-context", ...args);
    this["statusRebloggedBy"] = (...args) => this.request("gab-status-reblogged-by", ...args);
    this["statusStats"] = (...args) => this.request("gab-status-stats", ...args);
    this["statusThread"] = (...args) => this.request("gab-status-thread", ...args);
    this["suggestedAccounts"] = (...args) => this.request("gab-suggested-accounts", ...args);
    this["linksTimeline"] = (...args) => this.request("gab-links-timeline", ...args);
    this["pollsTimeline"] = (...args) => this.request("gab-polls-timeline", ...args);
    this["proTimeline"] = (...args) => this.request("gab-pro-timeline", ...args);
    this["videoTimeline"] = (...args) => this.request("gab-video-timeline", ...args);
  }
}

export { GabClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default GabClient;
