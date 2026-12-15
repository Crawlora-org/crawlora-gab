# Crawlora Gab JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `33`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| gab | `gab.account` | `gab-account` | `GET /gab/account` | `id` (query string required) | `ApiKeyAuth` | `GabAccountResponse` |  |
| gab | `gab.accountFeed` | `gab-account-feed` | `GET /gab/account/feed` | `id` (query string required)<br>`sort_by` (query "newest" \| "no-reposts" \| "top_today" \| "top_weekly" \| "top_monthly" \| "top_yearly" \| "top_all_time")<br>`only_comments` (query boolean)<br>`only_media` (query boolean)<br>`max_id` (query string)<br>`page` (query number) | `ApiKeyAuth` | `GabAccountFeedResponse` |  |
| gab | `gab.accountLookup` | `gab-account-lookup` | `GET /gab/account/lookup` | `username` (query string required) | `ApiKeyAuth` | `GabAccountLookupResponse` |  |
| gab | `gab.accountStatuses` | `gab-account-statuses` | `GET /gab/account/statuses` | `id` (query string required)<br>`max_id` (query string)<br>`pinned` (query boolean)<br>`only_media` (query boolean)<br>`exclude_replies` (query boolean) | `ApiKeyAuth` | `GabAccountStatusesResponse` |  |
| gab | `gab.business` | `gab-business` | `GET /gab/business` | `id` (query string required) | `ApiKeyAuth` | `GabBusinessResponse` |  |
| gab | `gab.businessBrowse` | `gab-business-browse` | `GET /gab/business/browse` | none | `ApiKeyAuth` | `GabBusinessBrowseResponse` |  |
| gab | `gab.businessCategories` | `gab-business-categories` | `GET /gab/business/categories` | none | `ApiKeyAuth` | `GabBusinessCategoriesResponse` |  |
| gab | `gab.businessSearch` | `gab-business-search` | `GET /gab/business/search` | `query` (query string)<br>`category_id` (query string)<br>`category_slug` (query string)<br>`page` (query number) | `ApiKeyAuth` | `GabBusinessSearchResponse` |  |
| gab | `gab.customEmojis` | `gab-custom-emojis` | `GET /gab/custom-emojis` | none | `ApiKeyAuth` | `GabCustomEmojisResponse` |  |
| gab | `gab.explore` | `gab-explore` | `GET /gab/explore` | `sort_by` (query "hot" \| "rising" \| "top_today" \| "top_weekly" \| "top_monthly" \| "top_yearly" \| "top_all_time")<br>`page` (query number) | `ApiKeyAuth` | `GabExploreResponse` |  |
| gab | `gab.group` | `gab-group` | `GET /gab/group` | `id` (query string required) | `ApiKeyAuth` | `GabGroupResponse` |  |
| gab | `gab.groupCategories` | `gab-group-categories` | `GET /gab/group/categories` | none | `ApiKeyAuth` | `GabGroupCategoriesResponse` |  |
| gab | `gab.groupPins` | `gab-group-pins` | `GET /gab/group/pins` | `id` (query string required) | `ApiKeyAuth` | `GabGroupPinsResponse` |  |
| gab | `gab.groupTimeline` | `gab-group-timeline` | `GET /gab/group/timeline` | `id` (query string required)<br>`sort_by` (query "hot" \| "newest" \| "recent" \| "rising" \| "top_today" \| "top_weekly" \| "top_monthly" \| "top_yearly" \| "top_all_time")<br>`page` (query number) | `ApiKeyAuth` | `GabGroupTimelineResponse` |  |
| gab | `gab.groupsFeatured` | `gab-groups-featured` | `GET /gab/groups/featured` | none | `ApiKeyAuth` | `GabGroupsFeaturedResponse` |  |
| gab | `gab.marketplaceAttributes` | `gab-marketplace-attributes` | `GET /gab/marketplace/attributes` | none | `ApiKeyAuth` | `GabMarketplaceAttributesResponse` |  |
| gab | `gab.marketplaceBrowse` | `gab-marketplace-browse` | `GET /gab/marketplace/browse` | none | `ApiKeyAuth` | `GabMarketplaceBrowseResponse` |  |
| gab | `gab.marketplaceCategories` | `gab-marketplace-categories` | `GET /gab/marketplace/categories` | none | `ApiKeyAuth` | `GabMarketplaceCategoriesResponse` |  |
| gab | `gab.marketplaceListing` | `gab-marketplace-listing` | `GET /gab/marketplace/listing` | `id` (query string required) | `ApiKeyAuth` | `GabMarketplaceListingResponse` |  |
| gab | `gab.marketplaceSearch` | `gab-marketplace-search` | `GET /gab/marketplace/search` | `query` (query string)<br>`category_id` (query string)<br>`category_slug` (query string)<br>`price_min` (query number)<br>`price_max` (query number)<br>`sort_by` (query "newest" \| "oldest" \| "price-asc" \| "price-desc")<br>`business_id` (query string)<br>`account_id` (query string)<br>`page` (query number) | `ApiKeyAuth` | `GabMarketplaceSearchResponse` |  |
| gab | `gab.popular` | `gab-popular` | `GET /gab/popular` | none | `ApiKeyAuth` | `GabPopularResponse` |  |
| gab | `gab.search` | `gab-search` | `GET /gab/search` | `q` (query string required)<br>`type` (query "top" \| "account" \| "group" \| "status" \| "link" \| "feed" \| "hashtag" \| "business")<br>`only_verified` (query boolean)<br>`page` (query number) | `ApiKeyAuth` | `GabSearchResponse` |  |
| gab | `gab.status` | `gab-status` | `GET /gab/status` | `id` (query string required) | `ApiKeyAuth` | `GabStatusResponse` |  |
| gab | `gab.statusComments` | `gab-status-comments` | `GET /gab/status/comments` | `id` (query string required)<br>`sort_by` (query "oldest" \| "newest" \| "most-liked")<br>`max_id` (query string)<br>`min_id` (query string) | `ApiKeyAuth` | `GabStatusCommentsResponse` |  |
| gab | `gab.statusContext` | `gab-status-context` | `GET /gab/status/context` | `id` (query string required) | `ApiKeyAuth` | `GabStatusContextResponse` |  |
| gab | `gab.statusRebloggedBy` | `gab-status-reblogged-by` | `GET /gab/status/reblogged-by` | `id` (query string required)<br>`max_id` (query string) | `ApiKeyAuth` | `GabStatusRebloggedByResponse` |  |
| gab | `gab.statusStats` | `gab-status-stats` | `GET /gab/status/stats` | `id` (query string required) | `ApiKeyAuth` | `GabStatusStatsResponse` |  |
| gab | `gab.statusThread` | `gab-status-thread` | `GET /gab/status/thread` | `id` (query string required)<br>`page` (query number)<br>`sort_by` (query "oldest" \| "newest" \| "most-liked") | `ApiKeyAuth` | `GabStatusThreadResponse` |  |
| gab | `gab.suggestedAccounts` | `gab-suggested-accounts` | `GET /gab/suggestions/verified` | none | `ApiKeyAuth` | `GabSuggestedAccountsResponse` |  |
| gab | `gab.linksTimeline` | `gab-links-timeline` | `GET /gab/timeline/links` | `sort_by` (query "hot" \| "newest" \| "recent" \| "top_today" \| "top_weekly" \| "top_monthly" \| "top_yearly" \| "top_all_time")<br>`page` (query number) | `ApiKeyAuth` | `GabLinksTimelineResponse` |  |
| gab | `gab.pollsTimeline` | `gab-polls-timeline` | `GET /gab/timeline/polls` | `sort_by` (query "hot" \| "newest" \| "recent" \| "rising" \| "most_votes" \| "top_today" \| "top_weekly" \| "top_monthly" \| "top_yearly" \| "top_all_time")<br>`page` (query number) | `ApiKeyAuth` | `GabPollsTimelineResponse` |  |
| gab | `gab.proTimeline` | `gab-pro-timeline` | `GET /gab/timeline/pro` | `sort_by` (query "hot" \| "newest" \| "recent" \| "top_today" \| "top_weekly" \| "top_monthly" \| "top_yearly" \| "top_all_time")<br>`media_type` (query "photos")<br>`page` (query number) | `ApiKeyAuth` | `GabProTimelineResponse` |  |
| gab | `gab.videoTimeline` | `gab-video-timeline` | `GET /gab/timeline/video` | `sort_by` (query "newest" \| "top_today" \| "top_weekly" \| "top_monthly" \| "top_yearly" \| "top_all_time")<br>`media_type` (query "clips")<br>`max_id` (query string) | `ApiKeyAuth` | `GabVideoTimelineResponse` |  |
