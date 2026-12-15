import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class GabClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  account(params: OperationParamsMap["gab-account"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  accountFeed(params: OperationParamsMap["gab-account-feed"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  accountLookup(params: OperationParamsMap["gab-account-lookup"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  accountStatuses(params: OperationParamsMap["gab-account-statuses"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  business(params: OperationParamsMap["gab-business"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  businessBrowse(params?: OperationParamsMap["gab-business-browse"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  businessCategories(params?: OperationParamsMap["gab-business-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  businessSearch(params?: OperationParamsMap["gab-business-search"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  customEmojis(params?: OperationParamsMap["gab-custom-emojis"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  explore(params?: OperationParamsMap["gab-explore"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  group(params: OperationParamsMap["gab-group"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  groupCategories(params?: OperationParamsMap["gab-group-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  groupPins(params: OperationParamsMap["gab-group-pins"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  groupTimeline(params: OperationParamsMap["gab-group-timeline"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  groupsFeatured(params?: OperationParamsMap["gab-groups-featured"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  marketplaceAttributes(params?: OperationParamsMap["gab-marketplace-attributes"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  marketplaceBrowse(params?: OperationParamsMap["gab-marketplace-browse"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  marketplaceCategories(params?: OperationParamsMap["gab-marketplace-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  marketplaceListing(params: OperationParamsMap["gab-marketplace-listing"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  marketplaceSearch(params?: OperationParamsMap["gab-marketplace-search"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  popular(params?: OperationParamsMap["gab-popular"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params: OperationParamsMap["gab-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  status(params: OperationParamsMap["gab-status"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statusComments(params: OperationParamsMap["gab-status-comments"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statusContext(params: OperationParamsMap["gab-status-context"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statusRebloggedBy(params: OperationParamsMap["gab-status-reblogged-by"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statusStats(params: OperationParamsMap["gab-status-stats"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statusThread(params: OperationParamsMap["gab-status-thread"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  suggestedAccounts(params?: OperationParamsMap["gab-suggested-accounts"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  linksTimeline(params?: OperationParamsMap["gab-links-timeline"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  pollsTimeline(params?: OperationParamsMap["gab-polls-timeline"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  proTimeline(params?: OperationParamsMap["gab-pro-timeline"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  videoTimeline(params?: OperationParamsMap["gab-video-timeline"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  account(params: OperationParamsMap["gab-account"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  accountFeed(params: OperationParamsMap["gab-account-feed"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  accountLookup(params: OperationParamsMap["gab-account-lookup"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  accountStatuses(params: OperationParamsMap["gab-account-statuses"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  business(params: OperationParamsMap["gab-business"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  businessBrowse(params?: OperationParamsMap["gab-business-browse"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  businessCategories(params?: OperationParamsMap["gab-business-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  businessSearch(params?: OperationParamsMap["gab-business-search"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  customEmojis(params?: OperationParamsMap["gab-custom-emojis"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  explore(params?: OperationParamsMap["gab-explore"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  group(params: OperationParamsMap["gab-group"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  groupCategories(params?: OperationParamsMap["gab-group-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  groupPins(params: OperationParamsMap["gab-group-pins"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  groupTimeline(params: OperationParamsMap["gab-group-timeline"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  groupsFeatured(params?: OperationParamsMap["gab-groups-featured"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  marketplaceAttributes(params?: OperationParamsMap["gab-marketplace-attributes"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  marketplaceBrowse(params?: OperationParamsMap["gab-marketplace-browse"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  marketplaceCategories(params?: OperationParamsMap["gab-marketplace-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  marketplaceListing(params: OperationParamsMap["gab-marketplace-listing"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  marketplaceSearch(params?: OperationParamsMap["gab-marketplace-search"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  popular(params?: OperationParamsMap["gab-popular"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params: OperationParamsMap["gab-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  status(params: OperationParamsMap["gab-status"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statusComments(params: OperationParamsMap["gab-status-comments"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statusContext(params: OperationParamsMap["gab-status-context"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statusRebloggedBy(params: OperationParamsMap["gab-status-reblogged-by"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statusStats(params: OperationParamsMap["gab-status-stats"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statusThread(params: OperationParamsMap["gab-status-thread"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  suggestedAccounts(params?: OperationParamsMap["gab-suggested-accounts"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  linksTimeline(params?: OperationParamsMap["gab-links-timeline"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  pollsTimeline(params?: OperationParamsMap["gab-polls-timeline"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  proTimeline(params?: OperationParamsMap["gab-pro-timeline"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  videoTimeline(params?: OperationParamsMap["gab-video-timeline"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  account(...args: OperationRequestArgs<"gab-account">): Promise<OperationResponseMap["gab-account"]>;
  accountFeed(...args: OperationRequestArgs<"gab-account-feed">): Promise<OperationResponseMap["gab-account-feed"]>;
  accountLookup(...args: OperationRequestArgs<"gab-account-lookup">): Promise<OperationResponseMap["gab-account-lookup"]>;
  accountStatuses(...args: OperationRequestArgs<"gab-account-statuses">): Promise<OperationResponseMap["gab-account-statuses"]>;
  business(...args: OperationRequestArgs<"gab-business">): Promise<OperationResponseMap["gab-business"]>;
  businessBrowse(...args: OperationRequestArgs<"gab-business-browse">): Promise<OperationResponseMap["gab-business-browse"]>;
  businessCategories(...args: OperationRequestArgs<"gab-business-categories">): Promise<OperationResponseMap["gab-business-categories"]>;
  businessSearch(...args: OperationRequestArgs<"gab-business-search">): Promise<OperationResponseMap["gab-business-search"]>;
  customEmojis(...args: OperationRequestArgs<"gab-custom-emojis">): Promise<OperationResponseMap["gab-custom-emojis"]>;
  explore(...args: OperationRequestArgs<"gab-explore">): Promise<OperationResponseMap["gab-explore"]>;
  group(...args: OperationRequestArgs<"gab-group">): Promise<OperationResponseMap["gab-group"]>;
  groupCategories(...args: OperationRequestArgs<"gab-group-categories">): Promise<OperationResponseMap["gab-group-categories"]>;
  groupPins(...args: OperationRequestArgs<"gab-group-pins">): Promise<OperationResponseMap["gab-group-pins"]>;
  groupTimeline(...args: OperationRequestArgs<"gab-group-timeline">): Promise<OperationResponseMap["gab-group-timeline"]>;
  groupsFeatured(...args: OperationRequestArgs<"gab-groups-featured">): Promise<OperationResponseMap["gab-groups-featured"]>;
  marketplaceAttributes(...args: OperationRequestArgs<"gab-marketplace-attributes">): Promise<OperationResponseMap["gab-marketplace-attributes"]>;
  marketplaceBrowse(...args: OperationRequestArgs<"gab-marketplace-browse">): Promise<OperationResponseMap["gab-marketplace-browse"]>;
  marketplaceCategories(...args: OperationRequestArgs<"gab-marketplace-categories">): Promise<OperationResponseMap["gab-marketplace-categories"]>;
  marketplaceListing(...args: OperationRequestArgs<"gab-marketplace-listing">): Promise<OperationResponseMap["gab-marketplace-listing"]>;
  marketplaceSearch(...args: OperationRequestArgs<"gab-marketplace-search">): Promise<OperationResponseMap["gab-marketplace-search"]>;
  popular(...args: OperationRequestArgs<"gab-popular">): Promise<OperationResponseMap["gab-popular"]>;
  search(...args: OperationRequestArgs<"gab-search">): Promise<OperationResponseMap["gab-search"]>;
  status(...args: OperationRequestArgs<"gab-status">): Promise<OperationResponseMap["gab-status"]>;
  statusComments(...args: OperationRequestArgs<"gab-status-comments">): Promise<OperationResponseMap["gab-status-comments"]>;
  statusContext(...args: OperationRequestArgs<"gab-status-context">): Promise<OperationResponseMap["gab-status-context"]>;
  statusRebloggedBy(...args: OperationRequestArgs<"gab-status-reblogged-by">): Promise<OperationResponseMap["gab-status-reblogged-by"]>;
  statusStats(...args: OperationRequestArgs<"gab-status-stats">): Promise<OperationResponseMap["gab-status-stats"]>;
  statusThread(...args: OperationRequestArgs<"gab-status-thread">): Promise<OperationResponseMap["gab-status-thread"]>;
  suggestedAccounts(...args: OperationRequestArgs<"gab-suggested-accounts">): Promise<OperationResponseMap["gab-suggested-accounts"]>;
  linksTimeline(...args: OperationRequestArgs<"gab-links-timeline">): Promise<OperationResponseMap["gab-links-timeline"]>;
  pollsTimeline(...args: OperationRequestArgs<"gab-polls-timeline">): Promise<OperationResponseMap["gab-polls-timeline"]>;
  proTimeline(...args: OperationRequestArgs<"gab-pro-timeline">): Promise<OperationResponseMap["gab-pro-timeline"]>;
  videoTimeline(...args: OperationRequestArgs<"gab-video-timeline">): Promise<OperationResponseMap["gab-video-timeline"]>;
}
export { GabClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default GabClient;
