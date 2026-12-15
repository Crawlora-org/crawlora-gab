# Crawlora Gab Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `33`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| gab | `gab.account` | `gab-account` | `GET /gab/account` | `id` (query String required) | `ApiKeyAuth` | `GabAccountResponse` |  |
| gab | `gab.account_feed` | `gab-account-feed` | `GET /gab/account/feed` | `id` (query String required)<br>`sort_by` (query String enum{newest, no-reposts, top_today, top_weekly, top_monthly, top_yearly, top_all_time})<br>`only_comments` (query bool)<br>`only_media` (query bool)<br>`max_id` (query String)<br>`page` (query i64) | `ApiKeyAuth` | `GabAccountFeedResponse` |  |
| gab | `gab.account_lookup` | `gab-account-lookup` | `GET /gab/account/lookup` | `username` (query String required) | `ApiKeyAuth` | `GabAccountLookupResponse` |  |
| gab | `gab.account_statuses` | `gab-account-statuses` | `GET /gab/account/statuses` | `id` (query String required)<br>`max_id` (query String)<br>`pinned` (query bool)<br>`only_media` (query bool)<br>`exclude_replies` (query bool) | `ApiKeyAuth` | `GabAccountStatusesResponse` |  |
| gab | `gab.business` | `gab-business` | `GET /gab/business` | `id` (query String required) | `ApiKeyAuth` | `GabBusinessResponse` |  |
| gab | `gab.business_browse` | `gab-business-browse` | `GET /gab/business/browse` | none | `ApiKeyAuth` | `GabBusinessBrowseResponse` |  |
| gab | `gab.business_categories` | `gab-business-categories` | `GET /gab/business/categories` | none | `ApiKeyAuth` | `GabBusinessCategoriesResponse` |  |
| gab | `gab.business_search` | `gab-business-search` | `GET /gab/business/search` | `query` (query String)<br>`category_id` (query String)<br>`category_slug` (query String)<br>`page` (query i64) | `ApiKeyAuth` | `GabBusinessSearchResponse` |  |
| gab | `gab.custom_emojis` | `gab-custom-emojis` | `GET /gab/custom-emojis` | none | `ApiKeyAuth` | `GabCustomEmojisResponse` |  |
| gab | `gab.explore` | `gab-explore` | `GET /gab/explore` | `sort_by` (query String enum{hot, rising, top_today, top_weekly, top_monthly, top_yearly, top_all_time})<br>`page` (query i64) | `ApiKeyAuth` | `GabExploreResponse` |  |
| gab | `gab.group` | `gab-group` | `GET /gab/group` | `id` (query String required) | `ApiKeyAuth` | `GabGroupResponse` |  |
| gab | `gab.group_categories` | `gab-group-categories` | `GET /gab/group/categories` | none | `ApiKeyAuth` | `GabGroupCategoriesResponse` |  |
| gab | `gab.group_pins` | `gab-group-pins` | `GET /gab/group/pins` | `id` (query String required) | `ApiKeyAuth` | `GabGroupPinsResponse` |  |
| gab | `gab.group_timeline` | `gab-group-timeline` | `GET /gab/group/timeline` | `id` (query String required)<br>`sort_by` (query String enum{hot, newest, recent, rising, top_today, top_weekly, top_monthly, top_yearly, top_all_time})<br>`page` (query i64) | `ApiKeyAuth` | `GabGroupTimelineResponse` |  |
| gab | `gab.groups_featured` | `gab-groups-featured` | `GET /gab/groups/featured` | none | `ApiKeyAuth` | `GabGroupsFeaturedResponse` |  |
| gab | `gab.marketplace_attributes` | `gab-marketplace-attributes` | `GET /gab/marketplace/attributes` | none | `ApiKeyAuth` | `GabMarketplaceAttributesResponse` |  |
| gab | `gab.marketplace_browse` | `gab-marketplace-browse` | `GET /gab/marketplace/browse` | none | `ApiKeyAuth` | `GabMarketplaceBrowseResponse` |  |
| gab | `gab.marketplace_categories` | `gab-marketplace-categories` | `GET /gab/marketplace/categories` | none | `ApiKeyAuth` | `GabMarketplaceCategoriesResponse` |  |
| gab | `gab.marketplace_listing` | `gab-marketplace-listing` | `GET /gab/marketplace/listing` | `id` (query String required) | `ApiKeyAuth` | `GabMarketplaceListingResponse` |  |
| gab | `gab.marketplace_search` | `gab-marketplace-search` | `GET /gab/marketplace/search` | `query` (query String)<br>`category_id` (query String)<br>`category_slug` (query String)<br>`price_min` (query i64)<br>`price_max` (query i64)<br>`sort_by` (query String enum{newest, oldest, price-asc, price-desc})<br>`business_id` (query String)<br>`account_id` (query String)<br>`page` (query i64) | `ApiKeyAuth` | `GabMarketplaceSearchResponse` |  |
| gab | `gab.popular` | `gab-popular` | `GET /gab/popular` | none | `ApiKeyAuth` | `GabPopularResponse` |  |
| gab | `gab.search` | `gab-search` | `GET /gab/search` | `q` (query String required)<br>`type` (query String enum{top, account, group, status, link, feed, hashtag, business})<br>`only_verified` (query bool)<br>`page` (query i64) | `ApiKeyAuth` | `GabSearchResponse` |  |
| gab | `gab.status` | `gab-status` | `GET /gab/status` | `id` (query String required) | `ApiKeyAuth` | `GabStatusResponse` |  |
| gab | `gab.status_comments` | `gab-status-comments` | `GET /gab/status/comments` | `id` (query String required)<br>`sort_by` (query String enum{oldest, newest, most-liked})<br>`max_id` (query String)<br>`min_id` (query String) | `ApiKeyAuth` | `GabStatusCommentsResponse` |  |
| gab | `gab.status_context` | `gab-status-context` | `GET /gab/status/context` | `id` (query String required) | `ApiKeyAuth` | `GabStatusContextResponse` |  |
| gab | `gab.status_reblogged_by` | `gab-status-reblogged-by` | `GET /gab/status/reblogged-by` | `id` (query String required)<br>`max_id` (query String) | `ApiKeyAuth` | `GabStatusRebloggedByResponse` |  |
| gab | `gab.status_stats` | `gab-status-stats` | `GET /gab/status/stats` | `id` (query String required) | `ApiKeyAuth` | `GabStatusStatsResponse` |  |
| gab | `gab.status_thread` | `gab-status-thread` | `GET /gab/status/thread` | `id` (query String required)<br>`page` (query i64)<br>`sort_by` (query String enum{oldest, newest, most-liked}) | `ApiKeyAuth` | `GabStatusThreadResponse` |  |
| gab | `gab.suggested_accounts` | `gab-suggested-accounts` | `GET /gab/suggestions/verified` | none | `ApiKeyAuth` | `GabSuggestedAccountsResponse` |  |
| gab | `gab.links_timeline` | `gab-links-timeline` | `GET /gab/timeline/links` | `sort_by` (query String enum{hot, newest, recent, top_today, top_weekly, top_monthly, top_yearly, top_all_time})<br>`page` (query i64) | `ApiKeyAuth` | `GabLinksTimelineResponse` |  |
| gab | `gab.polls_timeline` | `gab-polls-timeline` | `GET /gab/timeline/polls` | `sort_by` (query String enum{hot, newest, recent, rising, most_votes, top_today, top_weekly, top_monthly, top_yearly, top_all_time})<br>`page` (query i64) | `ApiKeyAuth` | `GabPollsTimelineResponse` |  |
| gab | `gab.pro_timeline` | `gab-pro-timeline` | `GET /gab/timeline/pro` | `sort_by` (query String enum{hot, newest, recent, top_today, top_weekly, top_monthly, top_yearly, top_all_time})<br>`media_type` (query String enum{photos})<br>`page` (query i64) | `ApiKeyAuth` | `GabProTimelineResponse` |  |
| gab | `gab.video_timeline` | `gab-video-timeline` | `GET /gab/timeline/video` | `sort_by` (query String enum{newest, top_today, top_weekly, top_monthly, top_yearly, top_all_time})<br>`media_type` (query String enum{clips})<br>`max_id` (query String) | `ApiKeyAuth` | `GabVideoTimelineResponse` |  |
