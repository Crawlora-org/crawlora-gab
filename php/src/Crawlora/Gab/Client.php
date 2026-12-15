<?php

declare(strict_types=1);

namespace Crawlora\Gab;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'gab';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 33;
    public const OPERATION_IDS = ["gab-account", "gab-account-feed", "gab-account-lookup", "gab-account-statuses", "gab-business", "gab-business-browse", "gab-business-categories", "gab-business-search", "gab-custom-emojis", "gab-explore", "gab-group", "gab-group-categories", "gab-group-pins", "gab-group-timeline", "gab-groups-featured", "gab-links-timeline", "gab-marketplace-attributes", "gab-marketplace-browse", "gab-marketplace-categories", "gab-marketplace-listing", "gab-marketplace-search", "gab-polls-timeline", "gab-popular", "gab-pro-timeline", "gab-search", "gab-status", "gab-status-comments", "gab-status-context", "gab-status-reblogged-by", "gab-status-stats", "gab-status-thread", "gab-suggested-accounts", "gab-video-timeline"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"gab-account": {"bodyParam": null, "bodyRequired": false, "id": "gab-account", "method": "GET", "params": [{"description": "Numeric Gab account id (from gab_account_lookup).", "in": "query", "name": "id", "required": true, "type": "string"}], "path": "/gab/account", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "gab-account-feed": {"bodyParam": null, "bodyRequired": false, "id": "gab-account-feed", "method": "GET", "params": [{"description": "Numeric Gab account id (from gab_account_lookup).", "in": "query", "name": "id", "required": true, "type": "string"}, {"description": "Feed order: newest, no-reposts (newest without reposts) or top posts of today, the week, month, year or all time. Default newest. Allowed values: newest, no-reposts, top_today, top_weekly, top_monthly, top_yearly, top_all_time.", "enum": ["newest", "no-reposts", "top_today", "top_weekly", "top_monthly", "top_yearly", "top_all_time"], "in": "query", "name": "sort_by", "type": "string"}, {"description": "Only the account's comments (replies) when true.", "in": "query", "name": "only_comments", "type": "boolean"}, {"description": "Only posts with media when true.", "in": "query", "name": "only_media", "type": "boolean"}, {"description": "Return posts older than this id; pass next.max_id from the previous page.", "in": "query", "name": "max_id", "type": "string"}, {"description": "1-based page of posts; pass next.page from the previous page.", "in": "query", "maximum": 1000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/gab/account/feed", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"enum": ["newest", "no-reposts", "top_today", "top_weekly", "top_monthly", "top_yearly", "top_all_time"], "in": "query", "name": "sort_by", "type": "string"}, {"in": "query", "name": "only_comments", "type": "boolean"}, {"in": "query", "name": "only_media", "type": "boolean"}, {"in": "query", "name": "max_id", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "gab-account-lookup": {"bodyParam": null, "bodyRequired": false, "id": "gab-account-lookup", "method": "GET", "params": [{"description": "Gab username without the leading @.", "in": "query", "name": "username", "required": true, "type": "string"}], "path": "/gab/account/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "username", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "gab-account-statuses": {"bodyParam": null, "bodyRequired": false, "id": "gab-account-statuses", "method": "GET", "params": [{"description": "Numeric Gab account id (from gab_account_lookup).", "in": "query", "name": "id", "required": true, "type": "string"}, {"description": "Return posts older than this id; pass next.max_id from the previous page.", "in": "query", "name": "max_id", "type": "string"}, {"description": "Only the account's pinned posts when true.", "in": "query", "name": "pinned", "type": "boolean"}, {"description": "Only posts with media attachments when true.", "in": "query", "name": "only_media", "type": "boolean"}, {"description": "Leave out replies when true.", "in": "query", "name": "exclude_replies", "type": "boolean"}], "path": "/gab/account/statuses", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "max_id", "type": "string"}, {"in": "query", "name": "pinned", "type": "boolean"}, {"in": "query", "name": "only_media", "type": "boolean"}, {"in": "query", "name": "exclude_replies", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "gab-business": {"bodyParam": null, "bodyRequired": false, "id": "gab-business", "method": "GET", "params": [{"description": "Numeric business id from gab_business_search or gab_business_browse.", "in": "query", "name": "id", "required": true, "type": "string"}], "path": "/gab/business", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "gab-business-browse": {"bodyParam": null, "bodyRequired": false, "id": "gab-business-browse", "method": "GET", "params": [], "path": "/gab/business/browse", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "gab-business-categories": {"bodyParam": null, "bodyRequired": false, "id": "gab-business-categories", "method": "GET", "params": [], "path": "/gab/business/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "gab-business-search": {"bodyParam": null, "bodyRequired": false, "id": "gab-business-search", "method": "GET", "params": [{"description": "Search text.", "in": "query", "name": "query", "type": "string"}, {"description": "Category id from gab_business_categories.", "in": "query", "name": "category_id", "type": "string"}, {"description": "Category slug from gab_business_categories.", "in": "query", "name": "category_slug", "type": "string"}, {"description": "1-based page of businesses; pass next.page from the previous page.", "in": "query", "maximum": 1000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/gab/business/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "type": "string"}, {"in": "query", "name": "category_id", "type": "string"}, {"in": "query", "name": "category_slug", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "gab-custom-emojis": {"bodyParam": null, "bodyRequired": false, "id": "gab-custom-emojis", "method": "GET", "params": [], "path": "/gab/custom-emojis", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "gab-explore": {"bodyParam": null, "bodyRequired": false, "id": "gab-explore", "method": "GET", "params": [{"description": "Feed order: hot, rising, or top posts of today, the week, month, year or all time. Default hot. Allowed values: hot, rising, top_today, top_weekly, top_monthly, top_yearly, top_all_time.", "enum": ["hot", "rising", "top_today", "top_weekly", "top_monthly", "top_yearly", "top_all_time"], "in": "query", "name": "sort_by", "type": "string"}, {"description": "1-based page of posts; pass next.page from the previous page.", "in": "query", "maximum": 1000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/gab/explore", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["hot", "rising", "top_today", "top_weekly", "top_monthly", "top_yearly", "top_all_time"], "in": "query", "name": "sort_by", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "gab-group": {"bodyParam": null, "bodyRequired": false, "id": "gab-group", "method": "GET", "params": [{"description": "Numeric group id.", "in": "query", "name": "id", "required": true, "type": "string"}], "path": "/gab/group", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "gab-group-categories": {"bodyParam": null, "bodyRequired": false, "id": "gab-group-categories", "method": "GET", "params": [], "path": "/gab/group/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "gab-group-pins": {"bodyParam": null, "bodyRequired": false, "id": "gab-group-pins", "method": "GET", "params": [{"description": "Numeric group id.", "in": "query", "name": "id", "required": true, "type": "string"}], "path": "/gab/group/pins", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "gab-group-timeline": {"bodyParam": null, "bodyRequired": false, "id": "gab-group-timeline", "method": "GET", "params": [{"description": "Numeric group id (from gab_groups_featured, gab_search or a post's group).", "in": "query", "name": "id", "required": true, "type": "string"}, {"description": "Feed order. Default newest. Allowed values: hot, newest, recent, rising, top_today, top_weekly, top_monthly, top_yearly, top_all_time.", "enum": ["hot", "newest", "recent", "rising", "top_today", "top_weekly", "top_monthly", "top_yearly", "top_all_time"], "in": "query", "name": "sort_by", "type": "string"}, {"description": "1-based page of posts; pass next.page from the previous page.", "in": "query", "maximum": 1000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/gab/group/timeline", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"enum": ["hot", "newest", "recent", "rising", "top_today", "top_weekly", "top_monthly", "top_yearly", "top_all_time"], "in": "query", "name": "sort_by", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "gab-groups-featured": {"bodyParam": null, "bodyRequired": false, "id": "gab-groups-featured", "method": "GET", "params": [], "path": "/gab/groups/featured", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "gab-links-timeline": {"bodyParam": null, "bodyRequired": false, "id": "gab-links-timeline", "method": "GET", "params": [{"description": "Feed order. Default hot. Allowed values: hot, newest, recent, top_today, top_weekly, top_monthly, top_yearly, top_all_time.", "enum": ["hot", "newest", "recent", "top_today", "top_weekly", "top_monthly", "top_yearly", "top_all_time"], "in": "query", "name": "sort_by", "type": "string"}, {"description": "1-based page of posts; pass next.page from the previous page.", "in": "query", "maximum": 1000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/gab/timeline/links", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["hot", "newest", "recent", "top_today", "top_weekly", "top_monthly", "top_yearly", "top_all_time"], "in": "query", "name": "sort_by", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "gab-marketplace-attributes": {"bodyParam": null, "bodyRequired": false, "id": "gab-marketplace-attributes", "method": "GET", "params": [], "path": "/gab/marketplace/attributes", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "gab-marketplace-browse": {"bodyParam": null, "bodyRequired": false, "id": "gab-marketplace-browse", "method": "GET", "params": [], "path": "/gab/marketplace/browse", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "gab-marketplace-categories": {"bodyParam": null, "bodyRequired": false, "id": "gab-marketplace-categories", "method": "GET", "params": [], "path": "/gab/marketplace/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "gab-marketplace-listing": {"bodyParam": null, "bodyRequired": false, "id": "gab-marketplace-listing", "method": "GET", "params": [{"description": "Numeric listing id from gab_marketplace_search.", "in": "query", "name": "id", "required": true, "type": "string"}], "path": "/gab/marketplace/listing", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "gab-marketplace-search": {"bodyParam": null, "bodyRequired": false, "id": "gab-marketplace-search", "method": "GET", "params": [{"description": "Search text.", "in": "query", "name": "query", "type": "string"}, {"description": "Category id from gab_marketplace_categories.", "in": "query", "name": "category_id", "type": "string"}, {"description": "Category slug from gab_marketplace_categories.", "in": "query", "name": "category_slug", "type": "string"}, {"description": "Minimum price.", "in": "query", "maximum": 100000000, "minimum": 0, "name": "price_min", "type": "integer"}, {"description": "Maximum price.", "in": "query", "maximum": 100000000, "minimum": 0, "name": "price_max", "type": "integer"}, {"description": "Listing order (default newest). Allowed values: newest, oldest, price-asc, price-desc.", "enum": ["newest", "oldest", "price-asc", "price-desc"], "in": "query", "name": "sort_by", "type": "string"}, {"description": "Only listings of this business.", "in": "query", "name": "business_id", "type": "string"}, {"description": "Only listings of this account.", "in": "query", "name": "account_id", "type": "string"}, {"description": "1-based page of listings; pass next.page from the previous page.", "in": "query", "maximum": 1000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/gab/marketplace/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "type": "string"}, {"in": "query", "name": "category_id", "type": "string"}, {"in": "query", "name": "category_slug", "type": "string"}, {"in": "query", "name": "price_min", "type": "integer"}, {"in": "query", "name": "price_max", "type": "integer"}, {"enum": ["newest", "oldest", "price-asc", "price-desc"], "in": "query", "name": "sort_by", "type": "string"}, {"in": "query", "name": "business_id", "type": "string"}, {"in": "query", "name": "account_id", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "gab-polls-timeline": {"bodyParam": null, "bodyRequired": false, "id": "gab-polls-timeline", "method": "GET", "params": [{"description": "Feed order. Default newest. Allowed values: hot, newest, recent, rising, most_votes, top_today, top_weekly, top_monthly, top_yearly, top_all_time.", "enum": ["hot", "newest", "recent", "rising", "most_votes", "top_today", "top_weekly", "top_monthly", "top_yearly", "top_all_time"], "in": "query", "name": "sort_by", "type": "string"}, {"description": "1-based page of posts; pass next.page from the previous page.", "in": "query", "maximum": 1000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/gab/timeline/polls", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["hot", "newest", "recent", "rising", "most_votes", "top_today", "top_weekly", "top_monthly", "top_yearly", "top_all_time"], "in": "query", "name": "sort_by", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "gab-popular": {"bodyParam": null, "bodyRequired": false, "id": "gab-popular", "method": "GET", "params": [], "path": "/gab/popular", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "gab-pro-timeline": {"bodyParam": null, "bodyRequired": false, "id": "gab-pro-timeline", "method": "GET", "params": [{"description": "Feed order: hot, newest, recent (latest comment activity) or top posts of a period. Default hot. Allowed values: hot, newest, recent, top_today, top_weekly, top_monthly, top_yearly, top_all_time.", "enum": ["hot", "newest", "recent", "top_today", "top_weekly", "top_monthly", "top_yearly", "top_all_time"], "in": "query", "name": "sort_by", "type": "string"}, {"description": "photos for photo posts only. Allowed values: photos.", "enum": ["photos"], "in": "query", "name": "media_type", "type": "string"}, {"description": "1-based page of posts; pass next.page from the previous page.", "in": "query", "maximum": 1000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/gab/timeline/pro", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["hot", "newest", "recent", "top_today", "top_weekly", "top_monthly", "top_yearly", "top_all_time"], "in": "query", "name": "sort_by", "type": "string"}, {"enum": ["photos"], "in": "query", "name": "media_type", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "gab-search": {"bodyParam": null, "bodyRequired": false, "id": "gab-search", "method": "GET", "params": [{"description": "Search text.", "in": "query", "name": "q", "required": true, "type": "string"}, {"description": "Result type (default top). Allowed values: top, account, group, status, link, feed, hashtag, business.", "enum": ["top", "account", "group", "status", "link", "feed", "hashtag", "business"], "in": "query", "name": "type", "type": "string"}, {"description": "Only verified accounts or groups when true.", "in": "query", "name": "only_verified", "type": "boolean"}, {"description": "1-based page of results; pass next.page from the previous page.", "in": "query", "maximum": 1000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/gab/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"enum": ["top", "account", "group", "status", "link", "feed", "hashtag", "business"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "only_verified", "type": "boolean"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "gab-status": {"bodyParam": null, "bodyRequired": false, "id": "gab-status", "method": "GET", "params": [{"description": "Numeric Gab post id (from a timeline, profile or search result).", "in": "query", "name": "id", "required": true, "type": "string"}], "path": "/gab/status", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "gab-status-comments": {"bodyParam": null, "bodyRequired": false, "id": "gab-status-comments", "method": "GET", "params": [{"description": "Numeric Gab post id (from a timeline, profile or search result).", "in": "query", "name": "id", "required": true, "type": "string"}, {"description": "Comment order (upstream default oldest). Allowed values: oldest, newest, most-liked.", "enum": ["oldest", "newest", "most-liked"], "in": "query", "name": "sort_by", "type": "string"}, {"description": "Continue after this comment; pass next.max_id from the previous page.", "in": "query", "name": "max_id", "type": "string"}, {"description": "Return comments before this one; pass prev.min_id.", "in": "query", "name": "min_id", "type": "string"}], "path": "/gab/status/comments", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"enum": ["oldest", "newest", "most-liked"], "in": "query", "name": "sort_by", "type": "string"}, {"in": "query", "name": "max_id", "type": "string"}, {"in": "query", "name": "min_id", "type": "string"}], "security": ["ApiKeyAuth"]}, "gab-status-context": {"bodyParam": null, "bodyRequired": false, "id": "gab-status-context", "method": "GET", "params": [{"description": "Numeric Gab post id (from a timeline, profile or search result).", "in": "query", "name": "id", "required": true, "type": "string"}], "path": "/gab/status/context", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "gab-status-reblogged-by": {"bodyParam": null, "bodyRequired": false, "id": "gab-status-reblogged-by", "method": "GET", "params": [{"description": "Numeric Gab post id (from a timeline, profile or search result).", "in": "query", "name": "id", "required": true, "type": "string"}, {"description": "Continue after this account; pass next.max_id from the previous page.", "in": "query", "name": "max_id", "type": "string"}], "path": "/gab/status/reblogged-by", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "max_id", "type": "string"}], "security": ["ApiKeyAuth"]}, "gab-status-stats": {"bodyParam": null, "bodyRequired": false, "id": "gab-status-stats", "method": "GET", "params": [{"description": "Numeric Gab post id (from a timeline, profile or search result).", "in": "query", "name": "id", "required": true, "type": "string"}], "path": "/gab/status/stats", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "gab-status-thread": {"bodyParam": null, "bodyRequired": false, "id": "gab-status-thread", "method": "GET", "params": [{"description": "Numeric Gab post id (from a timeline, profile or search result).", "in": "query", "name": "id", "required": true, "type": "string"}, {"description": "1-based page of replies; pass next.page from the previous page.", "in": "query", "maximum": 1000, "minimum": 1, "name": "page", "type": "integer"}, {"description": "Reply order (upstream default oldest). Allowed values: oldest, newest, most-liked.", "enum": ["oldest", "newest", "most-liked"], "in": "query", "name": "sort_by", "type": "string"}], "path": "/gab/status/thread", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["oldest", "newest", "most-liked"], "in": "query", "name": "sort_by", "type": "string"}], "security": ["ApiKeyAuth"]}, "gab-suggested-accounts": {"bodyParam": null, "bodyRequired": false, "id": "gab-suggested-accounts", "method": "GET", "params": [], "path": "/gab/suggestions/verified", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "gab-video-timeline": {"bodyParam": null, "bodyRequired": false, "id": "gab-video-timeline", "method": "GET", "params": [{"description": "Feed order. Default newest. Allowed values: newest, top_today, top_weekly, top_monthly, top_yearly, top_all_time.", "enum": ["newest", "top_today", "top_weekly", "top_monthly", "top_yearly", "top_all_time"], "in": "query", "name": "sort_by", "type": "string"}, {"description": "clips for short vertical videos only. Allowed values: clips.", "enum": ["clips"], "in": "query", "name": "media_type", "type": "string"}, {"description": "Return posts older than this id; pass next.max_id from the previous page.", "in": "query", "name": "max_id", "type": "string"}], "path": "/gab/timeline/video", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["newest", "top_today", "top_weekly", "top_monthly", "top_yearly", "top_all_time"], "in": "query", "name": "sort_by", "type": "string"}, {"enum": ["clips"], "in": "query", "name": "media_type", "type": "string"}, {"in": "query", "name": "max_id", "type": "string"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-gab-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function account(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("gab-account", $params, $responseType);
    }
    public function account_feed(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("gab-account-feed", $params, $responseType);
    }
    public function account_lookup(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("gab-account-lookup", $params, $responseType);
    }
    public function account_statuses(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("gab-account-statuses", $params, $responseType);
    }
    public function business(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("gab-business", $params, $responseType);
    }
    public function business_browse(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("gab-business-browse", $params, $responseType);
    }
    public function business_categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("gab-business-categories", $params, $responseType);
    }
    public function business_search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("gab-business-search", $params, $responseType);
    }
    public function custom_emojis(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("gab-custom-emojis", $params, $responseType);
    }
    public function explore(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("gab-explore", $params, $responseType);
    }
    public function group(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("gab-group", $params, $responseType);
    }
    public function group_categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("gab-group-categories", $params, $responseType);
    }
    public function group_pins(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("gab-group-pins", $params, $responseType);
    }
    public function group_timeline(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("gab-group-timeline", $params, $responseType);
    }
    public function groups_featured(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("gab-groups-featured", $params, $responseType);
    }
    public function marketplace_attributes(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("gab-marketplace-attributes", $params, $responseType);
    }
    public function marketplace_browse(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("gab-marketplace-browse", $params, $responseType);
    }
    public function marketplace_categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("gab-marketplace-categories", $params, $responseType);
    }
    public function marketplace_listing(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("gab-marketplace-listing", $params, $responseType);
    }
    public function marketplace_search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("gab-marketplace-search", $params, $responseType);
    }
    public function popular(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("gab-popular", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("gab-search", $params, $responseType);
    }
    public function status(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("gab-status", $params, $responseType);
    }
    public function status_comments(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("gab-status-comments", $params, $responseType);
    }
    public function status_context(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("gab-status-context", $params, $responseType);
    }
    public function status_reblogged_by(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("gab-status-reblogged-by", $params, $responseType);
    }
    public function status_stats(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("gab-status-stats", $params, $responseType);
    }
    public function status_thread(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("gab-status-thread", $params, $responseType);
    }
    public function suggested_accounts(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("gab-suggested-accounts", $params, $responseType);
    }
    public function links_timeline(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("gab-links-timeline", $params, $responseType);
    }
    public function polls_timeline(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("gab-polls-timeline", $params, $responseType);
    }
    public function pro_timeline(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("gab-pro-timeline", $params, $responseType);
    }
    public function video_timeline(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("gab-video-timeline", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
