from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelGabResponseDoc = TypedDict('ModelGabResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'msg': NotRequired[str],
}, total=False)

GabAccountResponse = ModelGabResponseDoc
GabAccountParams = TypedDict('GabAccountParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

GabAccountFeedResponse = ModelGabResponseDoc
GabAccountFeedParams = TypedDict('GabAccountFeedParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'sort_by': NotRequired[Literal['newest', 'no-reposts', 'top_today', 'top_weekly', 'top_monthly', 'top_yearly', 'top_all_time']],
    'only_comments': NotRequired[bool],
    'only_media': NotRequired[bool],
    'max_id': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

GabAccountLookupResponse = ModelGabResponseDoc
GabAccountLookupParams = TypedDict('GabAccountLookupParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
}, total=False)

GabAccountStatusesResponse = ModelGabResponseDoc
GabAccountStatusesParams = TypedDict('GabAccountStatusesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'max_id': NotRequired[str],
    'pinned': NotRequired[bool],
    'only_media': NotRequired[bool],
    'exclude_replies': NotRequired[bool],
}, total=False)

GabBusinessResponse = ModelGabResponseDoc
GabBusinessParams = TypedDict('GabBusinessParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

GabBusinessBrowseResponse = ModelGabResponseDoc
GabBusinessBrowseParams = TypedDict('GabBusinessBrowseParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

GabBusinessCategoriesResponse = ModelGabResponseDoc
GabBusinessCategoriesParams = TypedDict('GabBusinessCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

GabBusinessSearchResponse = ModelGabResponseDoc
GabBusinessSearchParams = TypedDict('GabBusinessSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': NotRequired[str],
    'category_id': NotRequired[str],
    'category_slug': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

GabCustomEmojisResponse = ModelGabResponseDoc
GabCustomEmojisParams = TypedDict('GabCustomEmojisParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

GabExploreResponse = ModelGabResponseDoc
GabExploreParams = TypedDict('GabExploreParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'sort_by': NotRequired[Literal['hot', 'rising', 'top_today', 'top_weekly', 'top_monthly', 'top_yearly', 'top_all_time']],
    'page': NotRequired[int],
}, total=False)

GabGroupResponse = ModelGabResponseDoc
GabGroupParams = TypedDict('GabGroupParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

GabGroupCategoriesResponse = ModelGabResponseDoc
GabGroupCategoriesParams = TypedDict('GabGroupCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

GabGroupPinsResponse = ModelGabResponseDoc
GabGroupPinsParams = TypedDict('GabGroupPinsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

GabGroupTimelineResponse = ModelGabResponseDoc
GabGroupTimelineParams = TypedDict('GabGroupTimelineParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'sort_by': NotRequired[Literal['hot', 'newest', 'recent', 'rising', 'top_today', 'top_weekly', 'top_monthly', 'top_yearly', 'top_all_time']],
    'page': NotRequired[int],
}, total=False)

GabGroupsFeaturedResponse = ModelGabResponseDoc
GabGroupsFeaturedParams = TypedDict('GabGroupsFeaturedParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

GabMarketplaceAttributesResponse = ModelGabResponseDoc
GabMarketplaceAttributesParams = TypedDict('GabMarketplaceAttributesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

GabMarketplaceBrowseResponse = ModelGabResponseDoc
GabMarketplaceBrowseParams = TypedDict('GabMarketplaceBrowseParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

GabMarketplaceCategoriesResponse = ModelGabResponseDoc
GabMarketplaceCategoriesParams = TypedDict('GabMarketplaceCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

GabMarketplaceListingResponse = ModelGabResponseDoc
GabMarketplaceListingParams = TypedDict('GabMarketplaceListingParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

GabMarketplaceSearchResponse = ModelGabResponseDoc
GabMarketplaceSearchParams = TypedDict('GabMarketplaceSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': NotRequired[str],
    'category_id': NotRequired[str],
    'category_slug': NotRequired[str],
    'price_min': NotRequired[int],
    'price_max': NotRequired[int],
    'sort_by': NotRequired[Literal['newest', 'oldest', 'price-asc', 'price-desc']],
    'business_id': NotRequired[str],
    'account_id': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

GabPopularResponse = ModelGabResponseDoc
GabPopularParams = TypedDict('GabPopularParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

GabSearchResponse = ModelGabResponseDoc
GabSearchParams = TypedDict('GabSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'type': NotRequired[Literal['top', 'account', 'group', 'status', 'link', 'feed', 'hashtag', 'business']],
    'only_verified': NotRequired[bool],
    'page': NotRequired[int],
}, total=False)

GabStatusResponse = ModelGabResponseDoc
GabStatusParams = TypedDict('GabStatusParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

GabStatusCommentsResponse = ModelGabResponseDoc
GabStatusCommentsParams = TypedDict('GabStatusCommentsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'sort_by': NotRequired[Literal['oldest', 'newest', 'most-liked']],
    'max_id': NotRequired[str],
    'min_id': NotRequired[str],
}, total=False)

GabStatusContextResponse = ModelGabResponseDoc
GabStatusContextParams = TypedDict('GabStatusContextParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

GabStatusRebloggedByResponse = ModelGabResponseDoc
GabStatusRebloggedByParams = TypedDict('GabStatusRebloggedByParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'max_id': NotRequired[str],
}, total=False)

GabStatusStatsResponse = ModelGabResponseDoc
GabStatusStatsParams = TypedDict('GabStatusStatsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

GabStatusThreadResponse = ModelGabResponseDoc
GabStatusThreadParams = TypedDict('GabStatusThreadParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'page': NotRequired[int],
    'sort_by': NotRequired[Literal['oldest', 'newest', 'most-liked']],
}, total=False)

GabSuggestedAccountsResponse = ModelGabResponseDoc
GabSuggestedAccountsParams = TypedDict('GabSuggestedAccountsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

GabLinksTimelineResponse = ModelGabResponseDoc
GabLinksTimelineParams = TypedDict('GabLinksTimelineParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'sort_by': NotRequired[Literal['hot', 'newest', 'recent', 'top_today', 'top_weekly', 'top_monthly', 'top_yearly', 'top_all_time']],
    'page': NotRequired[int],
}, total=False)

GabPollsTimelineResponse = ModelGabResponseDoc
GabPollsTimelineParams = TypedDict('GabPollsTimelineParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'sort_by': NotRequired[Literal['hot', 'newest', 'recent', 'rising', 'most_votes', 'top_today', 'top_weekly', 'top_monthly', 'top_yearly', 'top_all_time']],
    'page': NotRequired[int],
}, total=False)

GabProTimelineResponse = ModelGabResponseDoc
GabProTimelineParams = TypedDict('GabProTimelineParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'sort_by': NotRequired[Literal['hot', 'newest', 'recent', 'top_today', 'top_weekly', 'top_monthly', 'top_yearly', 'top_all_time']],
    'media_type': NotRequired[Literal['photos']],
    'page': NotRequired[int],
}, total=False)

GabVideoTimelineResponse = ModelGabResponseDoc
GabVideoTimelineParams = TypedDict('GabVideoTimelineParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'sort_by': NotRequired[Literal['newest', 'top_today', 'top_weekly', 'top_monthly', 'top_yearly', 'top_all_time']],
    'media_type': NotRequired[Literal['clips']],
    'max_id': NotRequired[str],
}, total=False)

class GabGroup:
    @overload
    def account(self, **params: Unpack[GabAccountStreamParams]) -> BinaryIO: ...
    @overload
    def account(self, **params: Unpack[GabAccountTextResponseParams]) -> str: ...
    @overload
    def account(self, **params: Unpack[GabAccountDefaultParams]) -> GabAccountResponse: ...
    @overload
    def account_feed(self, **params: Unpack[GabAccountFeedStreamParams]) -> BinaryIO: ...
    @overload
    def account_feed(self, **params: Unpack[GabAccountFeedTextResponseParams]) -> str: ...
    @overload
    def account_feed(self, **params: Unpack[GabAccountFeedDefaultParams]) -> GabAccountFeedResponse: ...
    @overload
    def account_lookup(self, **params: Unpack[GabAccountLookupStreamParams]) -> BinaryIO: ...
    @overload
    def account_lookup(self, **params: Unpack[GabAccountLookupTextResponseParams]) -> str: ...
    @overload
    def account_lookup(self, **params: Unpack[GabAccountLookupDefaultParams]) -> GabAccountLookupResponse: ...
    @overload
    def account_statuses(self, **params: Unpack[GabAccountStatusesStreamParams]) -> BinaryIO: ...
    @overload
    def account_statuses(self, **params: Unpack[GabAccountStatusesTextResponseParams]) -> str: ...
    @overload
    def account_statuses(self, **params: Unpack[GabAccountStatusesDefaultParams]) -> GabAccountStatusesResponse: ...
    @overload
    def business(self, **params: Unpack[GabBusinessStreamParams]) -> BinaryIO: ...
    @overload
    def business(self, **params: Unpack[GabBusinessTextResponseParams]) -> str: ...
    @overload
    def business(self, **params: Unpack[GabBusinessDefaultParams]) -> GabBusinessResponse: ...
    @overload
    def business_browse(self, **params: Unpack[GabBusinessBrowseStreamParams]) -> BinaryIO: ...
    @overload
    def business_browse(self, **params: Unpack[GabBusinessBrowseTextResponseParams]) -> str: ...
    @overload
    def business_browse(self, **params: Unpack[GabBusinessBrowseDefaultParams]) -> GabBusinessBrowseResponse: ...
    @overload
    def business_categories(self, **params: Unpack[GabBusinessCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def business_categories(self, **params: Unpack[GabBusinessCategoriesTextResponseParams]) -> str: ...
    @overload
    def business_categories(self, **params: Unpack[GabBusinessCategoriesDefaultParams]) -> GabBusinessCategoriesResponse: ...
    @overload
    def business_search(self, **params: Unpack[GabBusinessSearchStreamParams]) -> BinaryIO: ...
    @overload
    def business_search(self, **params: Unpack[GabBusinessSearchTextResponseParams]) -> str: ...
    @overload
    def business_search(self, **params: Unpack[GabBusinessSearchDefaultParams]) -> GabBusinessSearchResponse: ...
    @overload
    def custom_emojis(self, **params: Unpack[GabCustomEmojisStreamParams]) -> BinaryIO: ...
    @overload
    def custom_emojis(self, **params: Unpack[GabCustomEmojisTextResponseParams]) -> str: ...
    @overload
    def custom_emojis(self, **params: Unpack[GabCustomEmojisDefaultParams]) -> GabCustomEmojisResponse: ...
    @overload
    def explore(self, **params: Unpack[GabExploreStreamParams]) -> BinaryIO: ...
    @overload
    def explore(self, **params: Unpack[GabExploreTextResponseParams]) -> str: ...
    @overload
    def explore(self, **params: Unpack[GabExploreDefaultParams]) -> GabExploreResponse: ...
    @overload
    def group(self, **params: Unpack[GabGroupStreamParams]) -> BinaryIO: ...
    @overload
    def group(self, **params: Unpack[GabGroupTextResponseParams]) -> str: ...
    @overload
    def group(self, **params: Unpack[GabGroupDefaultParams]) -> GabGroupResponse: ...
    @overload
    def group_categories(self, **params: Unpack[GabGroupCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def group_categories(self, **params: Unpack[GabGroupCategoriesTextResponseParams]) -> str: ...
    @overload
    def group_categories(self, **params: Unpack[GabGroupCategoriesDefaultParams]) -> GabGroupCategoriesResponse: ...
    @overload
    def group_pins(self, **params: Unpack[GabGroupPinsStreamParams]) -> BinaryIO: ...
    @overload
    def group_pins(self, **params: Unpack[GabGroupPinsTextResponseParams]) -> str: ...
    @overload
    def group_pins(self, **params: Unpack[GabGroupPinsDefaultParams]) -> GabGroupPinsResponse: ...
    @overload
    def group_timeline(self, **params: Unpack[GabGroupTimelineStreamParams]) -> BinaryIO: ...
    @overload
    def group_timeline(self, **params: Unpack[GabGroupTimelineTextResponseParams]) -> str: ...
    @overload
    def group_timeline(self, **params: Unpack[GabGroupTimelineDefaultParams]) -> GabGroupTimelineResponse: ...
    @overload
    def groups_featured(self, **params: Unpack[GabGroupsFeaturedStreamParams]) -> BinaryIO: ...
    @overload
    def groups_featured(self, **params: Unpack[GabGroupsFeaturedTextResponseParams]) -> str: ...
    @overload
    def groups_featured(self, **params: Unpack[GabGroupsFeaturedDefaultParams]) -> GabGroupsFeaturedResponse: ...
    @overload
    def marketplace_attributes(self, **params: Unpack[GabMarketplaceAttributesStreamParams]) -> BinaryIO: ...
    @overload
    def marketplace_attributes(self, **params: Unpack[GabMarketplaceAttributesTextResponseParams]) -> str: ...
    @overload
    def marketplace_attributes(self, **params: Unpack[GabMarketplaceAttributesDefaultParams]) -> GabMarketplaceAttributesResponse: ...
    @overload
    def marketplace_browse(self, **params: Unpack[GabMarketplaceBrowseStreamParams]) -> BinaryIO: ...
    @overload
    def marketplace_browse(self, **params: Unpack[GabMarketplaceBrowseTextResponseParams]) -> str: ...
    @overload
    def marketplace_browse(self, **params: Unpack[GabMarketplaceBrowseDefaultParams]) -> GabMarketplaceBrowseResponse: ...
    @overload
    def marketplace_categories(self, **params: Unpack[GabMarketplaceCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def marketplace_categories(self, **params: Unpack[GabMarketplaceCategoriesTextResponseParams]) -> str: ...
    @overload
    def marketplace_categories(self, **params: Unpack[GabMarketplaceCategoriesDefaultParams]) -> GabMarketplaceCategoriesResponse: ...
    @overload
    def marketplace_listing(self, **params: Unpack[GabMarketplaceListingStreamParams]) -> BinaryIO: ...
    @overload
    def marketplace_listing(self, **params: Unpack[GabMarketplaceListingTextResponseParams]) -> str: ...
    @overload
    def marketplace_listing(self, **params: Unpack[GabMarketplaceListingDefaultParams]) -> GabMarketplaceListingResponse: ...
    @overload
    def marketplace_search(self, **params: Unpack[GabMarketplaceSearchStreamParams]) -> BinaryIO: ...
    @overload
    def marketplace_search(self, **params: Unpack[GabMarketplaceSearchTextResponseParams]) -> str: ...
    @overload
    def marketplace_search(self, **params: Unpack[GabMarketplaceSearchDefaultParams]) -> GabMarketplaceSearchResponse: ...
    @overload
    def popular(self, **params: Unpack[GabPopularStreamParams]) -> BinaryIO: ...
    @overload
    def popular(self, **params: Unpack[GabPopularTextResponseParams]) -> str: ...
    @overload
    def popular(self, **params: Unpack[GabPopularDefaultParams]) -> GabPopularResponse: ...
    @overload
    def search(self, **params: Unpack[GabSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[GabSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[GabSearchDefaultParams]) -> GabSearchResponse: ...
    @overload
    def status(self, **params: Unpack[GabStatusStreamParams]) -> BinaryIO: ...
    @overload
    def status(self, **params: Unpack[GabStatusTextResponseParams]) -> str: ...
    @overload
    def status(self, **params: Unpack[GabStatusDefaultParams]) -> GabStatusResponse: ...
    @overload
    def status_comments(self, **params: Unpack[GabStatusCommentsStreamParams]) -> BinaryIO: ...
    @overload
    def status_comments(self, **params: Unpack[GabStatusCommentsTextResponseParams]) -> str: ...
    @overload
    def status_comments(self, **params: Unpack[GabStatusCommentsDefaultParams]) -> GabStatusCommentsResponse: ...
    @overload
    def status_context(self, **params: Unpack[GabStatusContextStreamParams]) -> BinaryIO: ...
    @overload
    def status_context(self, **params: Unpack[GabStatusContextTextResponseParams]) -> str: ...
    @overload
    def status_context(self, **params: Unpack[GabStatusContextDefaultParams]) -> GabStatusContextResponse: ...
    @overload
    def status_reblogged_by(self, **params: Unpack[GabStatusRebloggedByStreamParams]) -> BinaryIO: ...
    @overload
    def status_reblogged_by(self, **params: Unpack[GabStatusRebloggedByTextResponseParams]) -> str: ...
    @overload
    def status_reblogged_by(self, **params: Unpack[GabStatusRebloggedByDefaultParams]) -> GabStatusRebloggedByResponse: ...
    @overload
    def status_stats(self, **params: Unpack[GabStatusStatsStreamParams]) -> BinaryIO: ...
    @overload
    def status_stats(self, **params: Unpack[GabStatusStatsTextResponseParams]) -> str: ...
    @overload
    def status_stats(self, **params: Unpack[GabStatusStatsDefaultParams]) -> GabStatusStatsResponse: ...
    @overload
    def status_thread(self, **params: Unpack[GabStatusThreadStreamParams]) -> BinaryIO: ...
    @overload
    def status_thread(self, **params: Unpack[GabStatusThreadTextResponseParams]) -> str: ...
    @overload
    def status_thread(self, **params: Unpack[GabStatusThreadDefaultParams]) -> GabStatusThreadResponse: ...
    @overload
    def suggested_accounts(self, **params: Unpack[GabSuggestedAccountsStreamParams]) -> BinaryIO: ...
    @overload
    def suggested_accounts(self, **params: Unpack[GabSuggestedAccountsTextResponseParams]) -> str: ...
    @overload
    def suggested_accounts(self, **params: Unpack[GabSuggestedAccountsDefaultParams]) -> GabSuggestedAccountsResponse: ...
    @overload
    def links_timeline(self, **params: Unpack[GabLinksTimelineStreamParams]) -> BinaryIO: ...
    @overload
    def links_timeline(self, **params: Unpack[GabLinksTimelineTextResponseParams]) -> str: ...
    @overload
    def links_timeline(self, **params: Unpack[GabLinksTimelineDefaultParams]) -> GabLinksTimelineResponse: ...
    @overload
    def polls_timeline(self, **params: Unpack[GabPollsTimelineStreamParams]) -> BinaryIO: ...
    @overload
    def polls_timeline(self, **params: Unpack[GabPollsTimelineTextResponseParams]) -> str: ...
    @overload
    def polls_timeline(self, **params: Unpack[GabPollsTimelineDefaultParams]) -> GabPollsTimelineResponse: ...
    @overload
    def pro_timeline(self, **params: Unpack[GabProTimelineStreamParams]) -> BinaryIO: ...
    @overload
    def pro_timeline(self, **params: Unpack[GabProTimelineTextResponseParams]) -> str: ...
    @overload
    def pro_timeline(self, **params: Unpack[GabProTimelineDefaultParams]) -> GabProTimelineResponse: ...
    @overload
    def video_timeline(self, **params: Unpack[GabVideoTimelineStreamParams]) -> BinaryIO: ...
    @overload
    def video_timeline(self, **params: Unpack[GabVideoTimelineTextResponseParams]) -> str: ...
    @overload
    def video_timeline(self, **params: Unpack[GabVideoTimelineDefaultParams]) -> GabVideoTimelineResponse: ...

OperationId = Literal[
    'gab-account',
    'gab-account-feed',
    'gab-account-lookup',
    'gab-account-statuses',
    'gab-business',
    'gab-business-browse',
    'gab-business-categories',
    'gab-business-search',
    'gab-custom-emojis',
    'gab-explore',
    'gab-group',
    'gab-group-categories',
    'gab-group-pins',
    'gab-group-timeline',
    'gab-groups-featured',
    'gab-marketplace-attributes',
    'gab-marketplace-browse',
    'gab-marketplace-categories',
    'gab-marketplace-listing',
    'gab-marketplace-search',
    'gab-popular',
    'gab-search',
    'gab-status',
    'gab-status-comments',
    'gab-status-context',
    'gab-status-reblogged-by',
    'gab-status-stats',
    'gab-status-thread',
    'gab-suggested-accounts',
    'gab-links-timeline',
    'gab-polls-timeline',
    'gab-pro-timeline',
    'gab-video-timeline',
]

class CrawloraClient:
    gab: GabGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['gab-account'],
        params: GabAccountParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabAccountResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['gab-account-feed'],
        params: GabAccountFeedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabAccountFeedResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['gab-account-lookup'],
        params: GabAccountLookupParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabAccountLookupResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['gab-account-statuses'],
        params: GabAccountStatusesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabAccountStatusesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['gab-business'],
        params: GabBusinessParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabBusinessResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['gab-business-browse'],
        params: GabBusinessBrowseParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabBusinessBrowseResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['gab-business-categories'],
        params: GabBusinessCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabBusinessCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['gab-business-search'],
        params: GabBusinessSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabBusinessSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['gab-custom-emojis'],
        params: GabCustomEmojisParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabCustomEmojisResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['gab-explore'],
        params: GabExploreParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabExploreResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['gab-group'],
        params: GabGroupParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabGroupResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['gab-group-categories'],
        params: GabGroupCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabGroupCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['gab-group-pins'],
        params: GabGroupPinsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabGroupPinsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['gab-group-timeline'],
        params: GabGroupTimelineParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabGroupTimelineResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['gab-groups-featured'],
        params: GabGroupsFeaturedParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabGroupsFeaturedResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['gab-marketplace-attributes'],
        params: GabMarketplaceAttributesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabMarketplaceAttributesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['gab-marketplace-browse'],
        params: GabMarketplaceBrowseParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabMarketplaceBrowseResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['gab-marketplace-categories'],
        params: GabMarketplaceCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabMarketplaceCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['gab-marketplace-listing'],
        params: GabMarketplaceListingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabMarketplaceListingResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['gab-marketplace-search'],
        params: GabMarketplaceSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabMarketplaceSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['gab-popular'],
        params: GabPopularParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabPopularResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['gab-search'],
        params: GabSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['gab-status'],
        params: GabStatusParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabStatusResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['gab-status-comments'],
        params: GabStatusCommentsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabStatusCommentsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['gab-status-context'],
        params: GabStatusContextParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabStatusContextResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['gab-status-reblogged-by'],
        params: GabStatusRebloggedByParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabStatusRebloggedByResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['gab-status-stats'],
        params: GabStatusStatsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabStatusStatsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['gab-status-thread'],
        params: GabStatusThreadParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabStatusThreadResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['gab-suggested-accounts'],
        params: GabSuggestedAccountsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabSuggestedAccountsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['gab-links-timeline'],
        params: GabLinksTimelineParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabLinksTimelineResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['gab-polls-timeline'],
        params: GabPollsTimelineParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabPollsTimelineResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['gab-pro-timeline'],
        params: GabProTimelineParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabProTimelineResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['gab-video-timeline'],
        params: GabVideoTimelineParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabVideoTimelineResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['gab-account'],
        params: GabAccountParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabAccountResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['gab-account-feed'],
        params: GabAccountFeedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabAccountFeedResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['gab-account-lookup'],
        params: GabAccountLookupParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabAccountLookupResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['gab-account-statuses'],
        params: GabAccountStatusesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabAccountStatusesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['gab-business'],
        params: GabBusinessParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabBusinessResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['gab-business-browse'],
        params: GabBusinessBrowseParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabBusinessBrowseResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['gab-business-categories'],
        params: GabBusinessCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabBusinessCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['gab-business-search'],
        params: GabBusinessSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabBusinessSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['gab-custom-emojis'],
        params: GabCustomEmojisParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabCustomEmojisResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['gab-explore'],
        params: GabExploreParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabExploreResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['gab-group'],
        params: GabGroupParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabGroupResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['gab-group-categories'],
        params: GabGroupCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabGroupCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['gab-group-pins'],
        params: GabGroupPinsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabGroupPinsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['gab-group-timeline'],
        params: GabGroupTimelineParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabGroupTimelineResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['gab-groups-featured'],
        params: GabGroupsFeaturedParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabGroupsFeaturedResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['gab-marketplace-attributes'],
        params: GabMarketplaceAttributesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabMarketplaceAttributesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['gab-marketplace-browse'],
        params: GabMarketplaceBrowseParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabMarketplaceBrowseResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['gab-marketplace-categories'],
        params: GabMarketplaceCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabMarketplaceCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['gab-marketplace-listing'],
        params: GabMarketplaceListingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabMarketplaceListingResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['gab-marketplace-search'],
        params: GabMarketplaceSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabMarketplaceSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['gab-popular'],
        params: GabPopularParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabPopularResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['gab-search'],
        params: GabSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['gab-status'],
        params: GabStatusParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabStatusResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['gab-status-comments'],
        params: GabStatusCommentsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabStatusCommentsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['gab-status-context'],
        params: GabStatusContextParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabStatusContextResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['gab-status-reblogged-by'],
        params: GabStatusRebloggedByParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabStatusRebloggedByResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['gab-status-stats'],
        params: GabStatusStatsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabStatusStatsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['gab-status-thread'],
        params: GabStatusThreadParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabStatusThreadResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['gab-suggested-accounts'],
        params: GabSuggestedAccountsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabSuggestedAccountsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['gab-links-timeline'],
        params: GabLinksTimelineParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabLinksTimelineResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['gab-polls-timeline'],
        params: GabPollsTimelineParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabPollsTimelineResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['gab-pro-timeline'],
        params: GabProTimelineParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabProTimelineResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['gab-video-timeline'],
        params: GabVideoTimelineParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GabVideoTimelineResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class GabClient(CrawloraClient):
    def __enter__(self) -> GabClient: ...
    @overload
    def account(self, **params: Unpack[GabAccountStreamParams]) -> BinaryIO: ...
    @overload
    def account(self, **params: Unpack[GabAccountTextResponseParams]) -> str: ...
    @overload
    def account(self, **params: Unpack[GabAccountDefaultParams]) -> GabAccountResponse: ...
    @overload
    def account_feed(self, **params: Unpack[GabAccountFeedStreamParams]) -> BinaryIO: ...
    @overload
    def account_feed(self, **params: Unpack[GabAccountFeedTextResponseParams]) -> str: ...
    @overload
    def account_feed(self, **params: Unpack[GabAccountFeedDefaultParams]) -> GabAccountFeedResponse: ...
    @overload
    def account_lookup(self, **params: Unpack[GabAccountLookupStreamParams]) -> BinaryIO: ...
    @overload
    def account_lookup(self, **params: Unpack[GabAccountLookupTextResponseParams]) -> str: ...
    @overload
    def account_lookup(self, **params: Unpack[GabAccountLookupDefaultParams]) -> GabAccountLookupResponse: ...
    @overload
    def account_statuses(self, **params: Unpack[GabAccountStatusesStreamParams]) -> BinaryIO: ...
    @overload
    def account_statuses(self, **params: Unpack[GabAccountStatusesTextResponseParams]) -> str: ...
    @overload
    def account_statuses(self, **params: Unpack[GabAccountStatusesDefaultParams]) -> GabAccountStatusesResponse: ...
    @overload
    def business(self, **params: Unpack[GabBusinessStreamParams]) -> BinaryIO: ...
    @overload
    def business(self, **params: Unpack[GabBusinessTextResponseParams]) -> str: ...
    @overload
    def business(self, **params: Unpack[GabBusinessDefaultParams]) -> GabBusinessResponse: ...
    @overload
    def business_browse(self, **params: Unpack[GabBusinessBrowseStreamParams]) -> BinaryIO: ...
    @overload
    def business_browse(self, **params: Unpack[GabBusinessBrowseTextResponseParams]) -> str: ...
    @overload
    def business_browse(self, **params: Unpack[GabBusinessBrowseDefaultParams]) -> GabBusinessBrowseResponse: ...
    @overload
    def business_categories(self, **params: Unpack[GabBusinessCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def business_categories(self, **params: Unpack[GabBusinessCategoriesTextResponseParams]) -> str: ...
    @overload
    def business_categories(self, **params: Unpack[GabBusinessCategoriesDefaultParams]) -> GabBusinessCategoriesResponse: ...
    @overload
    def business_search(self, **params: Unpack[GabBusinessSearchStreamParams]) -> BinaryIO: ...
    @overload
    def business_search(self, **params: Unpack[GabBusinessSearchTextResponseParams]) -> str: ...
    @overload
    def business_search(self, **params: Unpack[GabBusinessSearchDefaultParams]) -> GabBusinessSearchResponse: ...
    @overload
    def custom_emojis(self, **params: Unpack[GabCustomEmojisStreamParams]) -> BinaryIO: ...
    @overload
    def custom_emojis(self, **params: Unpack[GabCustomEmojisTextResponseParams]) -> str: ...
    @overload
    def custom_emojis(self, **params: Unpack[GabCustomEmojisDefaultParams]) -> GabCustomEmojisResponse: ...
    @overload
    def explore(self, **params: Unpack[GabExploreStreamParams]) -> BinaryIO: ...
    @overload
    def explore(self, **params: Unpack[GabExploreTextResponseParams]) -> str: ...
    @overload
    def explore(self, **params: Unpack[GabExploreDefaultParams]) -> GabExploreResponse: ...
    @overload
    def group(self, **params: Unpack[GabGroupStreamParams]) -> BinaryIO: ...
    @overload
    def group(self, **params: Unpack[GabGroupTextResponseParams]) -> str: ...
    @overload
    def group(self, **params: Unpack[GabGroupDefaultParams]) -> GabGroupResponse: ...
    @overload
    def group_categories(self, **params: Unpack[GabGroupCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def group_categories(self, **params: Unpack[GabGroupCategoriesTextResponseParams]) -> str: ...
    @overload
    def group_categories(self, **params: Unpack[GabGroupCategoriesDefaultParams]) -> GabGroupCategoriesResponse: ...
    @overload
    def group_pins(self, **params: Unpack[GabGroupPinsStreamParams]) -> BinaryIO: ...
    @overload
    def group_pins(self, **params: Unpack[GabGroupPinsTextResponseParams]) -> str: ...
    @overload
    def group_pins(self, **params: Unpack[GabGroupPinsDefaultParams]) -> GabGroupPinsResponse: ...
    @overload
    def group_timeline(self, **params: Unpack[GabGroupTimelineStreamParams]) -> BinaryIO: ...
    @overload
    def group_timeline(self, **params: Unpack[GabGroupTimelineTextResponseParams]) -> str: ...
    @overload
    def group_timeline(self, **params: Unpack[GabGroupTimelineDefaultParams]) -> GabGroupTimelineResponse: ...
    @overload
    def groups_featured(self, **params: Unpack[GabGroupsFeaturedStreamParams]) -> BinaryIO: ...
    @overload
    def groups_featured(self, **params: Unpack[GabGroupsFeaturedTextResponseParams]) -> str: ...
    @overload
    def groups_featured(self, **params: Unpack[GabGroupsFeaturedDefaultParams]) -> GabGroupsFeaturedResponse: ...
    @overload
    def marketplace_attributes(self, **params: Unpack[GabMarketplaceAttributesStreamParams]) -> BinaryIO: ...
    @overload
    def marketplace_attributes(self, **params: Unpack[GabMarketplaceAttributesTextResponseParams]) -> str: ...
    @overload
    def marketplace_attributes(self, **params: Unpack[GabMarketplaceAttributesDefaultParams]) -> GabMarketplaceAttributesResponse: ...
    @overload
    def marketplace_browse(self, **params: Unpack[GabMarketplaceBrowseStreamParams]) -> BinaryIO: ...
    @overload
    def marketplace_browse(self, **params: Unpack[GabMarketplaceBrowseTextResponseParams]) -> str: ...
    @overload
    def marketplace_browse(self, **params: Unpack[GabMarketplaceBrowseDefaultParams]) -> GabMarketplaceBrowseResponse: ...
    @overload
    def marketplace_categories(self, **params: Unpack[GabMarketplaceCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def marketplace_categories(self, **params: Unpack[GabMarketplaceCategoriesTextResponseParams]) -> str: ...
    @overload
    def marketplace_categories(self, **params: Unpack[GabMarketplaceCategoriesDefaultParams]) -> GabMarketplaceCategoriesResponse: ...
    @overload
    def marketplace_listing(self, **params: Unpack[GabMarketplaceListingStreamParams]) -> BinaryIO: ...
    @overload
    def marketplace_listing(self, **params: Unpack[GabMarketplaceListingTextResponseParams]) -> str: ...
    @overload
    def marketplace_listing(self, **params: Unpack[GabMarketplaceListingDefaultParams]) -> GabMarketplaceListingResponse: ...
    @overload
    def marketplace_search(self, **params: Unpack[GabMarketplaceSearchStreamParams]) -> BinaryIO: ...
    @overload
    def marketplace_search(self, **params: Unpack[GabMarketplaceSearchTextResponseParams]) -> str: ...
    @overload
    def marketplace_search(self, **params: Unpack[GabMarketplaceSearchDefaultParams]) -> GabMarketplaceSearchResponse: ...
    @overload
    def popular(self, **params: Unpack[GabPopularStreamParams]) -> BinaryIO: ...
    @overload
    def popular(self, **params: Unpack[GabPopularTextResponseParams]) -> str: ...
    @overload
    def popular(self, **params: Unpack[GabPopularDefaultParams]) -> GabPopularResponse: ...
    @overload
    def search(self, **params: Unpack[GabSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[GabSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[GabSearchDefaultParams]) -> GabSearchResponse: ...
    @overload
    def status(self, **params: Unpack[GabStatusStreamParams]) -> BinaryIO: ...
    @overload
    def status(self, **params: Unpack[GabStatusTextResponseParams]) -> str: ...
    @overload
    def status(self, **params: Unpack[GabStatusDefaultParams]) -> GabStatusResponse: ...
    @overload
    def status_comments(self, **params: Unpack[GabStatusCommentsStreamParams]) -> BinaryIO: ...
    @overload
    def status_comments(self, **params: Unpack[GabStatusCommentsTextResponseParams]) -> str: ...
    @overload
    def status_comments(self, **params: Unpack[GabStatusCommentsDefaultParams]) -> GabStatusCommentsResponse: ...
    @overload
    def status_context(self, **params: Unpack[GabStatusContextStreamParams]) -> BinaryIO: ...
    @overload
    def status_context(self, **params: Unpack[GabStatusContextTextResponseParams]) -> str: ...
    @overload
    def status_context(self, **params: Unpack[GabStatusContextDefaultParams]) -> GabStatusContextResponse: ...
    @overload
    def status_reblogged_by(self, **params: Unpack[GabStatusRebloggedByStreamParams]) -> BinaryIO: ...
    @overload
    def status_reblogged_by(self, **params: Unpack[GabStatusRebloggedByTextResponseParams]) -> str: ...
    @overload
    def status_reblogged_by(self, **params: Unpack[GabStatusRebloggedByDefaultParams]) -> GabStatusRebloggedByResponse: ...
    @overload
    def status_stats(self, **params: Unpack[GabStatusStatsStreamParams]) -> BinaryIO: ...
    @overload
    def status_stats(self, **params: Unpack[GabStatusStatsTextResponseParams]) -> str: ...
    @overload
    def status_stats(self, **params: Unpack[GabStatusStatsDefaultParams]) -> GabStatusStatsResponse: ...
    @overload
    def status_thread(self, **params: Unpack[GabStatusThreadStreamParams]) -> BinaryIO: ...
    @overload
    def status_thread(self, **params: Unpack[GabStatusThreadTextResponseParams]) -> str: ...
    @overload
    def status_thread(self, **params: Unpack[GabStatusThreadDefaultParams]) -> GabStatusThreadResponse: ...
    @overload
    def suggested_accounts(self, **params: Unpack[GabSuggestedAccountsStreamParams]) -> BinaryIO: ...
    @overload
    def suggested_accounts(self, **params: Unpack[GabSuggestedAccountsTextResponseParams]) -> str: ...
    @overload
    def suggested_accounts(self, **params: Unpack[GabSuggestedAccountsDefaultParams]) -> GabSuggestedAccountsResponse: ...
    @overload
    def links_timeline(self, **params: Unpack[GabLinksTimelineStreamParams]) -> BinaryIO: ...
    @overload
    def links_timeline(self, **params: Unpack[GabLinksTimelineTextResponseParams]) -> str: ...
    @overload
    def links_timeline(self, **params: Unpack[GabLinksTimelineDefaultParams]) -> GabLinksTimelineResponse: ...
    @overload
    def polls_timeline(self, **params: Unpack[GabPollsTimelineStreamParams]) -> BinaryIO: ...
    @overload
    def polls_timeline(self, **params: Unpack[GabPollsTimelineTextResponseParams]) -> str: ...
    @overload
    def polls_timeline(self, **params: Unpack[GabPollsTimelineDefaultParams]) -> GabPollsTimelineResponse: ...
    @overload
    def pro_timeline(self, **params: Unpack[GabProTimelineStreamParams]) -> BinaryIO: ...
    @overload
    def pro_timeline(self, **params: Unpack[GabProTimelineTextResponseParams]) -> str: ...
    @overload
    def pro_timeline(self, **params: Unpack[GabProTimelineDefaultParams]) -> GabProTimelineResponse: ...
    @overload
    def video_timeline(self, **params: Unpack[GabVideoTimelineStreamParams]) -> BinaryIO: ...
    @overload
    def video_timeline(self, **params: Unpack[GabVideoTimelineTextResponseParams]) -> str: ...
    @overload
    def video_timeline(self, **params: Unpack[GabVideoTimelineDefaultParams]) -> GabVideoTimelineResponse: ...

class AsyncGabClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncGabClient: ...
    gab: _AsyncGabGroup
    @overload
    async def account(self, **params: Unpack[GabAccountStreamParams]) -> BinaryIO: ...
    @overload
    async def account(self, **params: Unpack[GabAccountTextResponseParams]) -> str: ...
    @overload
    async def account(self, **params: Unpack[GabAccountDefaultParams]) -> GabAccountResponse: ...
    @overload
    async def account_feed(self, **params: Unpack[GabAccountFeedStreamParams]) -> BinaryIO: ...
    @overload
    async def account_feed(self, **params: Unpack[GabAccountFeedTextResponseParams]) -> str: ...
    @overload
    async def account_feed(self, **params: Unpack[GabAccountFeedDefaultParams]) -> GabAccountFeedResponse: ...
    @overload
    async def account_lookup(self, **params: Unpack[GabAccountLookupStreamParams]) -> BinaryIO: ...
    @overload
    async def account_lookup(self, **params: Unpack[GabAccountLookupTextResponseParams]) -> str: ...
    @overload
    async def account_lookup(self, **params: Unpack[GabAccountLookupDefaultParams]) -> GabAccountLookupResponse: ...
    @overload
    async def account_statuses(self, **params: Unpack[GabAccountStatusesStreamParams]) -> BinaryIO: ...
    @overload
    async def account_statuses(self, **params: Unpack[GabAccountStatusesTextResponseParams]) -> str: ...
    @overload
    async def account_statuses(self, **params: Unpack[GabAccountStatusesDefaultParams]) -> GabAccountStatusesResponse: ...
    @overload
    async def business(self, **params: Unpack[GabBusinessStreamParams]) -> BinaryIO: ...
    @overload
    async def business(self, **params: Unpack[GabBusinessTextResponseParams]) -> str: ...
    @overload
    async def business(self, **params: Unpack[GabBusinessDefaultParams]) -> GabBusinessResponse: ...
    @overload
    async def business_browse(self, **params: Unpack[GabBusinessBrowseStreamParams]) -> BinaryIO: ...
    @overload
    async def business_browse(self, **params: Unpack[GabBusinessBrowseTextResponseParams]) -> str: ...
    @overload
    async def business_browse(self, **params: Unpack[GabBusinessBrowseDefaultParams]) -> GabBusinessBrowseResponse: ...
    @overload
    async def business_categories(self, **params: Unpack[GabBusinessCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def business_categories(self, **params: Unpack[GabBusinessCategoriesTextResponseParams]) -> str: ...
    @overload
    async def business_categories(self, **params: Unpack[GabBusinessCategoriesDefaultParams]) -> GabBusinessCategoriesResponse: ...
    @overload
    async def business_search(self, **params: Unpack[GabBusinessSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def business_search(self, **params: Unpack[GabBusinessSearchTextResponseParams]) -> str: ...
    @overload
    async def business_search(self, **params: Unpack[GabBusinessSearchDefaultParams]) -> GabBusinessSearchResponse: ...
    @overload
    async def custom_emojis(self, **params: Unpack[GabCustomEmojisStreamParams]) -> BinaryIO: ...
    @overload
    async def custom_emojis(self, **params: Unpack[GabCustomEmojisTextResponseParams]) -> str: ...
    @overload
    async def custom_emojis(self, **params: Unpack[GabCustomEmojisDefaultParams]) -> GabCustomEmojisResponse: ...
    @overload
    async def explore(self, **params: Unpack[GabExploreStreamParams]) -> BinaryIO: ...
    @overload
    async def explore(self, **params: Unpack[GabExploreTextResponseParams]) -> str: ...
    @overload
    async def explore(self, **params: Unpack[GabExploreDefaultParams]) -> GabExploreResponse: ...
    @overload
    async def group(self, **params: Unpack[GabGroupStreamParams]) -> BinaryIO: ...
    @overload
    async def group(self, **params: Unpack[GabGroupTextResponseParams]) -> str: ...
    @overload
    async def group(self, **params: Unpack[GabGroupDefaultParams]) -> GabGroupResponse: ...
    @overload
    async def group_categories(self, **params: Unpack[GabGroupCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def group_categories(self, **params: Unpack[GabGroupCategoriesTextResponseParams]) -> str: ...
    @overload
    async def group_categories(self, **params: Unpack[GabGroupCategoriesDefaultParams]) -> GabGroupCategoriesResponse: ...
    @overload
    async def group_pins(self, **params: Unpack[GabGroupPinsStreamParams]) -> BinaryIO: ...
    @overload
    async def group_pins(self, **params: Unpack[GabGroupPinsTextResponseParams]) -> str: ...
    @overload
    async def group_pins(self, **params: Unpack[GabGroupPinsDefaultParams]) -> GabGroupPinsResponse: ...
    @overload
    async def group_timeline(self, **params: Unpack[GabGroupTimelineStreamParams]) -> BinaryIO: ...
    @overload
    async def group_timeline(self, **params: Unpack[GabGroupTimelineTextResponseParams]) -> str: ...
    @overload
    async def group_timeline(self, **params: Unpack[GabGroupTimelineDefaultParams]) -> GabGroupTimelineResponse: ...
    @overload
    async def groups_featured(self, **params: Unpack[GabGroupsFeaturedStreamParams]) -> BinaryIO: ...
    @overload
    async def groups_featured(self, **params: Unpack[GabGroupsFeaturedTextResponseParams]) -> str: ...
    @overload
    async def groups_featured(self, **params: Unpack[GabGroupsFeaturedDefaultParams]) -> GabGroupsFeaturedResponse: ...
    @overload
    async def marketplace_attributes(self, **params: Unpack[GabMarketplaceAttributesStreamParams]) -> BinaryIO: ...
    @overload
    async def marketplace_attributes(self, **params: Unpack[GabMarketplaceAttributesTextResponseParams]) -> str: ...
    @overload
    async def marketplace_attributes(self, **params: Unpack[GabMarketplaceAttributesDefaultParams]) -> GabMarketplaceAttributesResponse: ...
    @overload
    async def marketplace_browse(self, **params: Unpack[GabMarketplaceBrowseStreamParams]) -> BinaryIO: ...
    @overload
    async def marketplace_browse(self, **params: Unpack[GabMarketplaceBrowseTextResponseParams]) -> str: ...
    @overload
    async def marketplace_browse(self, **params: Unpack[GabMarketplaceBrowseDefaultParams]) -> GabMarketplaceBrowseResponse: ...
    @overload
    async def marketplace_categories(self, **params: Unpack[GabMarketplaceCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def marketplace_categories(self, **params: Unpack[GabMarketplaceCategoriesTextResponseParams]) -> str: ...
    @overload
    async def marketplace_categories(self, **params: Unpack[GabMarketplaceCategoriesDefaultParams]) -> GabMarketplaceCategoriesResponse: ...
    @overload
    async def marketplace_listing(self, **params: Unpack[GabMarketplaceListingStreamParams]) -> BinaryIO: ...
    @overload
    async def marketplace_listing(self, **params: Unpack[GabMarketplaceListingTextResponseParams]) -> str: ...
    @overload
    async def marketplace_listing(self, **params: Unpack[GabMarketplaceListingDefaultParams]) -> GabMarketplaceListingResponse: ...
    @overload
    async def marketplace_search(self, **params: Unpack[GabMarketplaceSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def marketplace_search(self, **params: Unpack[GabMarketplaceSearchTextResponseParams]) -> str: ...
    @overload
    async def marketplace_search(self, **params: Unpack[GabMarketplaceSearchDefaultParams]) -> GabMarketplaceSearchResponse: ...
    @overload
    async def popular(self, **params: Unpack[GabPopularStreamParams]) -> BinaryIO: ...
    @overload
    async def popular(self, **params: Unpack[GabPopularTextResponseParams]) -> str: ...
    @overload
    async def popular(self, **params: Unpack[GabPopularDefaultParams]) -> GabPopularResponse: ...
    @overload
    async def search(self, **params: Unpack[GabSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[GabSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[GabSearchDefaultParams]) -> GabSearchResponse: ...
    @overload
    async def status(self, **params: Unpack[GabStatusStreamParams]) -> BinaryIO: ...
    @overload
    async def status(self, **params: Unpack[GabStatusTextResponseParams]) -> str: ...
    @overload
    async def status(self, **params: Unpack[GabStatusDefaultParams]) -> GabStatusResponse: ...
    @overload
    async def status_comments(self, **params: Unpack[GabStatusCommentsStreamParams]) -> BinaryIO: ...
    @overload
    async def status_comments(self, **params: Unpack[GabStatusCommentsTextResponseParams]) -> str: ...
    @overload
    async def status_comments(self, **params: Unpack[GabStatusCommentsDefaultParams]) -> GabStatusCommentsResponse: ...
    @overload
    async def status_context(self, **params: Unpack[GabStatusContextStreamParams]) -> BinaryIO: ...
    @overload
    async def status_context(self, **params: Unpack[GabStatusContextTextResponseParams]) -> str: ...
    @overload
    async def status_context(self, **params: Unpack[GabStatusContextDefaultParams]) -> GabStatusContextResponse: ...
    @overload
    async def status_reblogged_by(self, **params: Unpack[GabStatusRebloggedByStreamParams]) -> BinaryIO: ...
    @overload
    async def status_reblogged_by(self, **params: Unpack[GabStatusRebloggedByTextResponseParams]) -> str: ...
    @overload
    async def status_reblogged_by(self, **params: Unpack[GabStatusRebloggedByDefaultParams]) -> GabStatusRebloggedByResponse: ...
    @overload
    async def status_stats(self, **params: Unpack[GabStatusStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def status_stats(self, **params: Unpack[GabStatusStatsTextResponseParams]) -> str: ...
    @overload
    async def status_stats(self, **params: Unpack[GabStatusStatsDefaultParams]) -> GabStatusStatsResponse: ...
    @overload
    async def status_thread(self, **params: Unpack[GabStatusThreadStreamParams]) -> BinaryIO: ...
    @overload
    async def status_thread(self, **params: Unpack[GabStatusThreadTextResponseParams]) -> str: ...
    @overload
    async def status_thread(self, **params: Unpack[GabStatusThreadDefaultParams]) -> GabStatusThreadResponse: ...
    @overload
    async def suggested_accounts(self, **params: Unpack[GabSuggestedAccountsStreamParams]) -> BinaryIO: ...
    @overload
    async def suggested_accounts(self, **params: Unpack[GabSuggestedAccountsTextResponseParams]) -> str: ...
    @overload
    async def suggested_accounts(self, **params: Unpack[GabSuggestedAccountsDefaultParams]) -> GabSuggestedAccountsResponse: ...
    @overload
    async def links_timeline(self, **params: Unpack[GabLinksTimelineStreamParams]) -> BinaryIO: ...
    @overload
    async def links_timeline(self, **params: Unpack[GabLinksTimelineTextResponseParams]) -> str: ...
    @overload
    async def links_timeline(self, **params: Unpack[GabLinksTimelineDefaultParams]) -> GabLinksTimelineResponse: ...
    @overload
    async def polls_timeline(self, **params: Unpack[GabPollsTimelineStreamParams]) -> BinaryIO: ...
    @overload
    async def polls_timeline(self, **params: Unpack[GabPollsTimelineTextResponseParams]) -> str: ...
    @overload
    async def polls_timeline(self, **params: Unpack[GabPollsTimelineDefaultParams]) -> GabPollsTimelineResponse: ...
    @overload
    async def pro_timeline(self, **params: Unpack[GabProTimelineStreamParams]) -> BinaryIO: ...
    @overload
    async def pro_timeline(self, **params: Unpack[GabProTimelineTextResponseParams]) -> str: ...
    @overload
    async def pro_timeline(self, **params: Unpack[GabProTimelineDefaultParams]) -> GabProTimelineResponse: ...
    @overload
    async def video_timeline(self, **params: Unpack[GabVideoTimelineStreamParams]) -> BinaryIO: ...
    @overload
    async def video_timeline(self, **params: Unpack[GabVideoTimelineTextResponseParams]) -> str: ...
    @overload
    async def video_timeline(self, **params: Unpack[GabVideoTimelineDefaultParams]) -> GabVideoTimelineResponse: ...

class _AsyncGabGroup:
    @overload
    async def account(self, **params: Unpack[GabAccountStreamParams]) -> BinaryIO: ...
    @overload
    async def account(self, **params: Unpack[GabAccountTextResponseParams]) -> str: ...
    @overload
    async def account(self, **params: Unpack[GabAccountDefaultParams]) -> GabAccountResponse: ...
    @overload
    async def account_feed(self, **params: Unpack[GabAccountFeedStreamParams]) -> BinaryIO: ...
    @overload
    async def account_feed(self, **params: Unpack[GabAccountFeedTextResponseParams]) -> str: ...
    @overload
    async def account_feed(self, **params: Unpack[GabAccountFeedDefaultParams]) -> GabAccountFeedResponse: ...
    @overload
    async def account_lookup(self, **params: Unpack[GabAccountLookupStreamParams]) -> BinaryIO: ...
    @overload
    async def account_lookup(self, **params: Unpack[GabAccountLookupTextResponseParams]) -> str: ...
    @overload
    async def account_lookup(self, **params: Unpack[GabAccountLookupDefaultParams]) -> GabAccountLookupResponse: ...
    @overload
    async def account_statuses(self, **params: Unpack[GabAccountStatusesStreamParams]) -> BinaryIO: ...
    @overload
    async def account_statuses(self, **params: Unpack[GabAccountStatusesTextResponseParams]) -> str: ...
    @overload
    async def account_statuses(self, **params: Unpack[GabAccountStatusesDefaultParams]) -> GabAccountStatusesResponse: ...
    @overload
    async def business(self, **params: Unpack[GabBusinessStreamParams]) -> BinaryIO: ...
    @overload
    async def business(self, **params: Unpack[GabBusinessTextResponseParams]) -> str: ...
    @overload
    async def business(self, **params: Unpack[GabBusinessDefaultParams]) -> GabBusinessResponse: ...
    @overload
    async def business_browse(self, **params: Unpack[GabBusinessBrowseStreamParams]) -> BinaryIO: ...
    @overload
    async def business_browse(self, **params: Unpack[GabBusinessBrowseTextResponseParams]) -> str: ...
    @overload
    async def business_browse(self, **params: Unpack[GabBusinessBrowseDefaultParams]) -> GabBusinessBrowseResponse: ...
    @overload
    async def business_categories(self, **params: Unpack[GabBusinessCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def business_categories(self, **params: Unpack[GabBusinessCategoriesTextResponseParams]) -> str: ...
    @overload
    async def business_categories(self, **params: Unpack[GabBusinessCategoriesDefaultParams]) -> GabBusinessCategoriesResponse: ...
    @overload
    async def business_search(self, **params: Unpack[GabBusinessSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def business_search(self, **params: Unpack[GabBusinessSearchTextResponseParams]) -> str: ...
    @overload
    async def business_search(self, **params: Unpack[GabBusinessSearchDefaultParams]) -> GabBusinessSearchResponse: ...
    @overload
    async def custom_emojis(self, **params: Unpack[GabCustomEmojisStreamParams]) -> BinaryIO: ...
    @overload
    async def custom_emojis(self, **params: Unpack[GabCustomEmojisTextResponseParams]) -> str: ...
    @overload
    async def custom_emojis(self, **params: Unpack[GabCustomEmojisDefaultParams]) -> GabCustomEmojisResponse: ...
    @overload
    async def explore(self, **params: Unpack[GabExploreStreamParams]) -> BinaryIO: ...
    @overload
    async def explore(self, **params: Unpack[GabExploreTextResponseParams]) -> str: ...
    @overload
    async def explore(self, **params: Unpack[GabExploreDefaultParams]) -> GabExploreResponse: ...
    @overload
    async def group(self, **params: Unpack[GabGroupStreamParams]) -> BinaryIO: ...
    @overload
    async def group(self, **params: Unpack[GabGroupTextResponseParams]) -> str: ...
    @overload
    async def group(self, **params: Unpack[GabGroupDefaultParams]) -> GabGroupResponse: ...
    @overload
    async def group_categories(self, **params: Unpack[GabGroupCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def group_categories(self, **params: Unpack[GabGroupCategoriesTextResponseParams]) -> str: ...
    @overload
    async def group_categories(self, **params: Unpack[GabGroupCategoriesDefaultParams]) -> GabGroupCategoriesResponse: ...
    @overload
    async def group_pins(self, **params: Unpack[GabGroupPinsStreamParams]) -> BinaryIO: ...
    @overload
    async def group_pins(self, **params: Unpack[GabGroupPinsTextResponseParams]) -> str: ...
    @overload
    async def group_pins(self, **params: Unpack[GabGroupPinsDefaultParams]) -> GabGroupPinsResponse: ...
    @overload
    async def group_timeline(self, **params: Unpack[GabGroupTimelineStreamParams]) -> BinaryIO: ...
    @overload
    async def group_timeline(self, **params: Unpack[GabGroupTimelineTextResponseParams]) -> str: ...
    @overload
    async def group_timeline(self, **params: Unpack[GabGroupTimelineDefaultParams]) -> GabGroupTimelineResponse: ...
    @overload
    async def groups_featured(self, **params: Unpack[GabGroupsFeaturedStreamParams]) -> BinaryIO: ...
    @overload
    async def groups_featured(self, **params: Unpack[GabGroupsFeaturedTextResponseParams]) -> str: ...
    @overload
    async def groups_featured(self, **params: Unpack[GabGroupsFeaturedDefaultParams]) -> GabGroupsFeaturedResponse: ...
    @overload
    async def marketplace_attributes(self, **params: Unpack[GabMarketplaceAttributesStreamParams]) -> BinaryIO: ...
    @overload
    async def marketplace_attributes(self, **params: Unpack[GabMarketplaceAttributesTextResponseParams]) -> str: ...
    @overload
    async def marketplace_attributes(self, **params: Unpack[GabMarketplaceAttributesDefaultParams]) -> GabMarketplaceAttributesResponse: ...
    @overload
    async def marketplace_browse(self, **params: Unpack[GabMarketplaceBrowseStreamParams]) -> BinaryIO: ...
    @overload
    async def marketplace_browse(self, **params: Unpack[GabMarketplaceBrowseTextResponseParams]) -> str: ...
    @overload
    async def marketplace_browse(self, **params: Unpack[GabMarketplaceBrowseDefaultParams]) -> GabMarketplaceBrowseResponse: ...
    @overload
    async def marketplace_categories(self, **params: Unpack[GabMarketplaceCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def marketplace_categories(self, **params: Unpack[GabMarketplaceCategoriesTextResponseParams]) -> str: ...
    @overload
    async def marketplace_categories(self, **params: Unpack[GabMarketplaceCategoriesDefaultParams]) -> GabMarketplaceCategoriesResponse: ...
    @overload
    async def marketplace_listing(self, **params: Unpack[GabMarketplaceListingStreamParams]) -> BinaryIO: ...
    @overload
    async def marketplace_listing(self, **params: Unpack[GabMarketplaceListingTextResponseParams]) -> str: ...
    @overload
    async def marketplace_listing(self, **params: Unpack[GabMarketplaceListingDefaultParams]) -> GabMarketplaceListingResponse: ...
    @overload
    async def marketplace_search(self, **params: Unpack[GabMarketplaceSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def marketplace_search(self, **params: Unpack[GabMarketplaceSearchTextResponseParams]) -> str: ...
    @overload
    async def marketplace_search(self, **params: Unpack[GabMarketplaceSearchDefaultParams]) -> GabMarketplaceSearchResponse: ...
    @overload
    async def popular(self, **params: Unpack[GabPopularStreamParams]) -> BinaryIO: ...
    @overload
    async def popular(self, **params: Unpack[GabPopularTextResponseParams]) -> str: ...
    @overload
    async def popular(self, **params: Unpack[GabPopularDefaultParams]) -> GabPopularResponse: ...
    @overload
    async def search(self, **params: Unpack[GabSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[GabSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[GabSearchDefaultParams]) -> GabSearchResponse: ...
    @overload
    async def status(self, **params: Unpack[GabStatusStreamParams]) -> BinaryIO: ...
    @overload
    async def status(self, **params: Unpack[GabStatusTextResponseParams]) -> str: ...
    @overload
    async def status(self, **params: Unpack[GabStatusDefaultParams]) -> GabStatusResponse: ...
    @overload
    async def status_comments(self, **params: Unpack[GabStatusCommentsStreamParams]) -> BinaryIO: ...
    @overload
    async def status_comments(self, **params: Unpack[GabStatusCommentsTextResponseParams]) -> str: ...
    @overload
    async def status_comments(self, **params: Unpack[GabStatusCommentsDefaultParams]) -> GabStatusCommentsResponse: ...
    @overload
    async def status_context(self, **params: Unpack[GabStatusContextStreamParams]) -> BinaryIO: ...
    @overload
    async def status_context(self, **params: Unpack[GabStatusContextTextResponseParams]) -> str: ...
    @overload
    async def status_context(self, **params: Unpack[GabStatusContextDefaultParams]) -> GabStatusContextResponse: ...
    @overload
    async def status_reblogged_by(self, **params: Unpack[GabStatusRebloggedByStreamParams]) -> BinaryIO: ...
    @overload
    async def status_reblogged_by(self, **params: Unpack[GabStatusRebloggedByTextResponseParams]) -> str: ...
    @overload
    async def status_reblogged_by(self, **params: Unpack[GabStatusRebloggedByDefaultParams]) -> GabStatusRebloggedByResponse: ...
    @overload
    async def status_stats(self, **params: Unpack[GabStatusStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def status_stats(self, **params: Unpack[GabStatusStatsTextResponseParams]) -> str: ...
    @overload
    async def status_stats(self, **params: Unpack[GabStatusStatsDefaultParams]) -> GabStatusStatsResponse: ...
    @overload
    async def status_thread(self, **params: Unpack[GabStatusThreadStreamParams]) -> BinaryIO: ...
    @overload
    async def status_thread(self, **params: Unpack[GabStatusThreadTextResponseParams]) -> str: ...
    @overload
    async def status_thread(self, **params: Unpack[GabStatusThreadDefaultParams]) -> GabStatusThreadResponse: ...
    @overload
    async def suggested_accounts(self, **params: Unpack[GabSuggestedAccountsStreamParams]) -> BinaryIO: ...
    @overload
    async def suggested_accounts(self, **params: Unpack[GabSuggestedAccountsTextResponseParams]) -> str: ...
    @overload
    async def suggested_accounts(self, **params: Unpack[GabSuggestedAccountsDefaultParams]) -> GabSuggestedAccountsResponse: ...
    @overload
    async def links_timeline(self, **params: Unpack[GabLinksTimelineStreamParams]) -> BinaryIO: ...
    @overload
    async def links_timeline(self, **params: Unpack[GabLinksTimelineTextResponseParams]) -> str: ...
    @overload
    async def links_timeline(self, **params: Unpack[GabLinksTimelineDefaultParams]) -> GabLinksTimelineResponse: ...
    @overload
    async def polls_timeline(self, **params: Unpack[GabPollsTimelineStreamParams]) -> BinaryIO: ...
    @overload
    async def polls_timeline(self, **params: Unpack[GabPollsTimelineTextResponseParams]) -> str: ...
    @overload
    async def polls_timeline(self, **params: Unpack[GabPollsTimelineDefaultParams]) -> GabPollsTimelineResponse: ...
    @overload
    async def pro_timeline(self, **params: Unpack[GabProTimelineStreamParams]) -> BinaryIO: ...
    @overload
    async def pro_timeline(self, **params: Unpack[GabProTimelineTextResponseParams]) -> str: ...
    @overload
    async def pro_timeline(self, **params: Unpack[GabProTimelineDefaultParams]) -> GabProTimelineResponse: ...
    @overload
    async def video_timeline(self, **params: Unpack[GabVideoTimelineStreamParams]) -> BinaryIO: ...
    @overload
    async def video_timeline(self, **params: Unpack[GabVideoTimelineTextResponseParams]) -> str: ...
    @overload
    async def video_timeline(self, **params: Unpack[GabVideoTimelineDefaultParams]) -> GabVideoTimelineResponse: ...

GabAccountDefaultParams = TypedDict('GabAccountDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

GabAccountTextResponseParams = TypedDict('GabAccountTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

GabAccountStreamParams = TypedDict('GabAccountStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

GabAccountFeedDefaultParams = TypedDict('GabAccountFeedDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'sort_by': NotRequired[Literal['newest', 'no-reposts', 'top_today', 'top_weekly', 'top_monthly', 'top_yearly', 'top_all_time']],
    'only_comments': NotRequired[bool],
    'only_media': NotRequired[bool],
    'max_id': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

GabAccountFeedTextResponseParams = TypedDict('GabAccountFeedTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'sort_by': NotRequired[Literal['newest', 'no-reposts', 'top_today', 'top_weekly', 'top_monthly', 'top_yearly', 'top_all_time']],
    'only_comments': NotRequired[bool],
    'only_media': NotRequired[bool],
    'max_id': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

GabAccountFeedStreamParams = TypedDict('GabAccountFeedStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'sort_by': NotRequired[Literal['newest', 'no-reposts', 'top_today', 'top_weekly', 'top_monthly', 'top_yearly', 'top_all_time']],
    'only_comments': NotRequired[bool],
    'only_media': NotRequired[bool],
    'max_id': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

GabAccountLookupDefaultParams = TypedDict('GabAccountLookupDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
}, total=False)

GabAccountLookupTextResponseParams = TypedDict('GabAccountLookupTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
}, total=False)

GabAccountLookupStreamParams = TypedDict('GabAccountLookupStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
}, total=False)

GabAccountStatusesDefaultParams = TypedDict('GabAccountStatusesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'max_id': NotRequired[str],
    'pinned': NotRequired[bool],
    'only_media': NotRequired[bool],
    'exclude_replies': NotRequired[bool],
}, total=False)

GabAccountStatusesTextResponseParams = TypedDict('GabAccountStatusesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'max_id': NotRequired[str],
    'pinned': NotRequired[bool],
    'only_media': NotRequired[bool],
    'exclude_replies': NotRequired[bool],
}, total=False)

GabAccountStatusesStreamParams = TypedDict('GabAccountStatusesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'max_id': NotRequired[str],
    'pinned': NotRequired[bool],
    'only_media': NotRequired[bool],
    'exclude_replies': NotRequired[bool],
}, total=False)

GabBusinessDefaultParams = TypedDict('GabBusinessDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

GabBusinessTextResponseParams = TypedDict('GabBusinessTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

GabBusinessStreamParams = TypedDict('GabBusinessStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

GabBusinessBrowseDefaultParams = TypedDict('GabBusinessBrowseDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

GabBusinessBrowseTextResponseParams = TypedDict('GabBusinessBrowseTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

GabBusinessBrowseStreamParams = TypedDict('GabBusinessBrowseStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

GabBusinessCategoriesDefaultParams = TypedDict('GabBusinessCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

GabBusinessCategoriesTextResponseParams = TypedDict('GabBusinessCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

GabBusinessCategoriesStreamParams = TypedDict('GabBusinessCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

GabBusinessSearchDefaultParams = TypedDict('GabBusinessSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': NotRequired[str],
    'category_id': NotRequired[str],
    'category_slug': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

GabBusinessSearchTextResponseParams = TypedDict('GabBusinessSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': NotRequired[str],
    'category_id': NotRequired[str],
    'category_slug': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

GabBusinessSearchStreamParams = TypedDict('GabBusinessSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': NotRequired[str],
    'category_id': NotRequired[str],
    'category_slug': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

GabCustomEmojisDefaultParams = TypedDict('GabCustomEmojisDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

GabCustomEmojisTextResponseParams = TypedDict('GabCustomEmojisTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

GabCustomEmojisStreamParams = TypedDict('GabCustomEmojisStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

GabExploreDefaultParams = TypedDict('GabExploreDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'sort_by': NotRequired[Literal['hot', 'rising', 'top_today', 'top_weekly', 'top_monthly', 'top_yearly', 'top_all_time']],
    'page': NotRequired[int],
}, total=False)

GabExploreTextResponseParams = TypedDict('GabExploreTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'sort_by': NotRequired[Literal['hot', 'rising', 'top_today', 'top_weekly', 'top_monthly', 'top_yearly', 'top_all_time']],
    'page': NotRequired[int],
}, total=False)

GabExploreStreamParams = TypedDict('GabExploreStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'sort_by': NotRequired[Literal['hot', 'rising', 'top_today', 'top_weekly', 'top_monthly', 'top_yearly', 'top_all_time']],
    'page': NotRequired[int],
}, total=False)

GabGroupDefaultParams = TypedDict('GabGroupDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

GabGroupTextResponseParams = TypedDict('GabGroupTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

GabGroupStreamParams = TypedDict('GabGroupStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

GabGroupCategoriesDefaultParams = TypedDict('GabGroupCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

GabGroupCategoriesTextResponseParams = TypedDict('GabGroupCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

GabGroupCategoriesStreamParams = TypedDict('GabGroupCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

GabGroupPinsDefaultParams = TypedDict('GabGroupPinsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

GabGroupPinsTextResponseParams = TypedDict('GabGroupPinsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

GabGroupPinsStreamParams = TypedDict('GabGroupPinsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

GabGroupTimelineDefaultParams = TypedDict('GabGroupTimelineDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'sort_by': NotRequired[Literal['hot', 'newest', 'recent', 'rising', 'top_today', 'top_weekly', 'top_monthly', 'top_yearly', 'top_all_time']],
    'page': NotRequired[int],
}, total=False)

GabGroupTimelineTextResponseParams = TypedDict('GabGroupTimelineTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'sort_by': NotRequired[Literal['hot', 'newest', 'recent', 'rising', 'top_today', 'top_weekly', 'top_monthly', 'top_yearly', 'top_all_time']],
    'page': NotRequired[int],
}, total=False)

GabGroupTimelineStreamParams = TypedDict('GabGroupTimelineStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'sort_by': NotRequired[Literal['hot', 'newest', 'recent', 'rising', 'top_today', 'top_weekly', 'top_monthly', 'top_yearly', 'top_all_time']],
    'page': NotRequired[int],
}, total=False)

GabGroupsFeaturedDefaultParams = TypedDict('GabGroupsFeaturedDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

GabGroupsFeaturedTextResponseParams = TypedDict('GabGroupsFeaturedTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

GabGroupsFeaturedStreamParams = TypedDict('GabGroupsFeaturedStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

GabMarketplaceAttributesDefaultParams = TypedDict('GabMarketplaceAttributesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

GabMarketplaceAttributesTextResponseParams = TypedDict('GabMarketplaceAttributesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

GabMarketplaceAttributesStreamParams = TypedDict('GabMarketplaceAttributesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

GabMarketplaceBrowseDefaultParams = TypedDict('GabMarketplaceBrowseDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

GabMarketplaceBrowseTextResponseParams = TypedDict('GabMarketplaceBrowseTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

GabMarketplaceBrowseStreamParams = TypedDict('GabMarketplaceBrowseStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

GabMarketplaceCategoriesDefaultParams = TypedDict('GabMarketplaceCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

GabMarketplaceCategoriesTextResponseParams = TypedDict('GabMarketplaceCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

GabMarketplaceCategoriesStreamParams = TypedDict('GabMarketplaceCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

GabMarketplaceListingDefaultParams = TypedDict('GabMarketplaceListingDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

GabMarketplaceListingTextResponseParams = TypedDict('GabMarketplaceListingTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

GabMarketplaceListingStreamParams = TypedDict('GabMarketplaceListingStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

GabMarketplaceSearchDefaultParams = TypedDict('GabMarketplaceSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': NotRequired[str],
    'category_id': NotRequired[str],
    'category_slug': NotRequired[str],
    'price_min': NotRequired[int],
    'price_max': NotRequired[int],
    'sort_by': NotRequired[Literal['newest', 'oldest', 'price-asc', 'price-desc']],
    'business_id': NotRequired[str],
    'account_id': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

GabMarketplaceSearchTextResponseParams = TypedDict('GabMarketplaceSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': NotRequired[str],
    'category_id': NotRequired[str],
    'category_slug': NotRequired[str],
    'price_min': NotRequired[int],
    'price_max': NotRequired[int],
    'sort_by': NotRequired[Literal['newest', 'oldest', 'price-asc', 'price-desc']],
    'business_id': NotRequired[str],
    'account_id': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

GabMarketplaceSearchStreamParams = TypedDict('GabMarketplaceSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': NotRequired[str],
    'category_id': NotRequired[str],
    'category_slug': NotRequired[str],
    'price_min': NotRequired[int],
    'price_max': NotRequired[int],
    'sort_by': NotRequired[Literal['newest', 'oldest', 'price-asc', 'price-desc']],
    'business_id': NotRequired[str],
    'account_id': NotRequired[str],
    'page': NotRequired[int],
}, total=False)

GabPopularDefaultParams = TypedDict('GabPopularDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

GabPopularTextResponseParams = TypedDict('GabPopularTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

GabPopularStreamParams = TypedDict('GabPopularStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

GabSearchDefaultParams = TypedDict('GabSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'type': NotRequired[Literal['top', 'account', 'group', 'status', 'link', 'feed', 'hashtag', 'business']],
    'only_verified': NotRequired[bool],
    'page': NotRequired[int],
}, total=False)

GabSearchTextResponseParams = TypedDict('GabSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'type': NotRequired[Literal['top', 'account', 'group', 'status', 'link', 'feed', 'hashtag', 'business']],
    'only_verified': NotRequired[bool],
    'page': NotRequired[int],
}, total=False)

GabSearchStreamParams = TypedDict('GabSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'type': NotRequired[Literal['top', 'account', 'group', 'status', 'link', 'feed', 'hashtag', 'business']],
    'only_verified': NotRequired[bool],
    'page': NotRequired[int],
}, total=False)

GabStatusDefaultParams = TypedDict('GabStatusDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

GabStatusTextResponseParams = TypedDict('GabStatusTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

GabStatusStreamParams = TypedDict('GabStatusStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

GabStatusCommentsDefaultParams = TypedDict('GabStatusCommentsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'sort_by': NotRequired[Literal['oldest', 'newest', 'most-liked']],
    'max_id': NotRequired[str],
    'min_id': NotRequired[str],
}, total=False)

GabStatusCommentsTextResponseParams = TypedDict('GabStatusCommentsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'sort_by': NotRequired[Literal['oldest', 'newest', 'most-liked']],
    'max_id': NotRequired[str],
    'min_id': NotRequired[str],
}, total=False)

GabStatusCommentsStreamParams = TypedDict('GabStatusCommentsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'sort_by': NotRequired[Literal['oldest', 'newest', 'most-liked']],
    'max_id': NotRequired[str],
    'min_id': NotRequired[str],
}, total=False)

GabStatusContextDefaultParams = TypedDict('GabStatusContextDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

GabStatusContextTextResponseParams = TypedDict('GabStatusContextTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

GabStatusContextStreamParams = TypedDict('GabStatusContextStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

GabStatusRebloggedByDefaultParams = TypedDict('GabStatusRebloggedByDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'max_id': NotRequired[str],
}, total=False)

GabStatusRebloggedByTextResponseParams = TypedDict('GabStatusRebloggedByTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'max_id': NotRequired[str],
}, total=False)

GabStatusRebloggedByStreamParams = TypedDict('GabStatusRebloggedByStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'max_id': NotRequired[str],
}, total=False)

GabStatusStatsDefaultParams = TypedDict('GabStatusStatsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

GabStatusStatsTextResponseParams = TypedDict('GabStatusStatsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

GabStatusStatsStreamParams = TypedDict('GabStatusStatsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

GabStatusThreadDefaultParams = TypedDict('GabStatusThreadDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'page': NotRequired[int],
    'sort_by': NotRequired[Literal['oldest', 'newest', 'most-liked']],
}, total=False)

GabStatusThreadTextResponseParams = TypedDict('GabStatusThreadTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'page': NotRequired[int],
    'sort_by': NotRequired[Literal['oldest', 'newest', 'most-liked']],
}, total=False)

GabStatusThreadStreamParams = TypedDict('GabStatusThreadStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'page': NotRequired[int],
    'sort_by': NotRequired[Literal['oldest', 'newest', 'most-liked']],
}, total=False)

GabSuggestedAccountsDefaultParams = TypedDict('GabSuggestedAccountsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

GabSuggestedAccountsTextResponseParams = TypedDict('GabSuggestedAccountsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

GabSuggestedAccountsStreamParams = TypedDict('GabSuggestedAccountsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

GabLinksTimelineDefaultParams = TypedDict('GabLinksTimelineDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'sort_by': NotRequired[Literal['hot', 'newest', 'recent', 'top_today', 'top_weekly', 'top_monthly', 'top_yearly', 'top_all_time']],
    'page': NotRequired[int],
}, total=False)

GabLinksTimelineTextResponseParams = TypedDict('GabLinksTimelineTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'sort_by': NotRequired[Literal['hot', 'newest', 'recent', 'top_today', 'top_weekly', 'top_monthly', 'top_yearly', 'top_all_time']],
    'page': NotRequired[int],
}, total=False)

GabLinksTimelineStreamParams = TypedDict('GabLinksTimelineStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'sort_by': NotRequired[Literal['hot', 'newest', 'recent', 'top_today', 'top_weekly', 'top_monthly', 'top_yearly', 'top_all_time']],
    'page': NotRequired[int],
}, total=False)

GabPollsTimelineDefaultParams = TypedDict('GabPollsTimelineDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'sort_by': NotRequired[Literal['hot', 'newest', 'recent', 'rising', 'most_votes', 'top_today', 'top_weekly', 'top_monthly', 'top_yearly', 'top_all_time']],
    'page': NotRequired[int],
}, total=False)

GabPollsTimelineTextResponseParams = TypedDict('GabPollsTimelineTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'sort_by': NotRequired[Literal['hot', 'newest', 'recent', 'rising', 'most_votes', 'top_today', 'top_weekly', 'top_monthly', 'top_yearly', 'top_all_time']],
    'page': NotRequired[int],
}, total=False)

GabPollsTimelineStreamParams = TypedDict('GabPollsTimelineStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'sort_by': NotRequired[Literal['hot', 'newest', 'recent', 'rising', 'most_votes', 'top_today', 'top_weekly', 'top_monthly', 'top_yearly', 'top_all_time']],
    'page': NotRequired[int],
}, total=False)

GabProTimelineDefaultParams = TypedDict('GabProTimelineDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'sort_by': NotRequired[Literal['hot', 'newest', 'recent', 'top_today', 'top_weekly', 'top_monthly', 'top_yearly', 'top_all_time']],
    'media_type': NotRequired[Literal['photos']],
    'page': NotRequired[int],
}, total=False)

GabProTimelineTextResponseParams = TypedDict('GabProTimelineTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'sort_by': NotRequired[Literal['hot', 'newest', 'recent', 'top_today', 'top_weekly', 'top_monthly', 'top_yearly', 'top_all_time']],
    'media_type': NotRequired[Literal['photos']],
    'page': NotRequired[int],
}, total=False)

GabProTimelineStreamParams = TypedDict('GabProTimelineStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'sort_by': NotRequired[Literal['hot', 'newest', 'recent', 'top_today', 'top_weekly', 'top_monthly', 'top_yearly', 'top_all_time']],
    'media_type': NotRequired[Literal['photos']],
    'page': NotRequired[int],
}, total=False)

GabVideoTimelineDefaultParams = TypedDict('GabVideoTimelineDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'sort_by': NotRequired[Literal['newest', 'top_today', 'top_weekly', 'top_monthly', 'top_yearly', 'top_all_time']],
    'media_type': NotRequired[Literal['clips']],
    'max_id': NotRequired[str],
}, total=False)

GabVideoTimelineTextResponseParams = TypedDict('GabVideoTimelineTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'sort_by': NotRequired[Literal['newest', 'top_today', 'top_weekly', 'top_monthly', 'top_yearly', 'top_all_time']],
    'media_type': NotRequired[Literal['clips']],
    'max_id': NotRequired[str],
}, total=False)

GabVideoTimelineStreamParams = TypedDict('GabVideoTimelineStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'sort_by': NotRequired[Literal['newest', 'top_today', 'top_weekly', 'top_monthly', 'top_yearly', 'top_all_time']],
    'media_type': NotRequired[Literal['clips']],
    'max_id': NotRequired[str],
}, total=False)
