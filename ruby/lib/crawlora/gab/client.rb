require "json"
require "net/http"
require "uri"

module Crawlora
  module Gab
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"gab-account": {"bodyParam": null, "bodyRequired": false, "id": "gab-account", "method": "GET", "params": [{"description": "Numeric Gab account id (from gab_account_lookup).", "in": "query", "name": "id", "required": true, "type": "string"}], "path": "/gab/account", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "gab-account-feed": {"bodyParam": null, "bodyRequired": false, "id": "gab-account-feed", "method": "GET", "params": [{"description": "Numeric Gab account id (from gab_account_lookup).", "in": "query", "name": "id", "required": true, "type": "string"}, {"description": "Feed order: newest, no-reposts (newest without reposts) or top posts of today, the week, month, year or all time. Default newest. Allowed values: newest, no-reposts, top_today, top_weekly, top_monthly, top_yearly, top_all_time.", "enum": ["newest", "no-reposts", "top_today", "top_weekly", "top_monthly", "top_yearly", "top_all_time"], "in": "query", "name": "sort_by", "type": "string"}, {"description": "Only the account's comments (replies) when true.", "in": "query", "name": "only_comments", "type": "boolean"}, {"description": "Only posts with media when true.", "in": "query", "name": "only_media", "type": "boolean"}, {"description": "Return posts older than this id; pass next.max_id from the previous page.", "in": "query", "name": "max_id", "type": "string"}, {"description": "1-based page of posts; pass next.page from the previous page.", "in": "query", "maximum": 1000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/gab/account/feed", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"enum": ["newest", "no-reposts", "top_today", "top_weekly", "top_monthly", "top_yearly", "top_all_time"], "in": "query", "name": "sort_by", "type": "string"}, {"in": "query", "name": "only_comments", "type": "boolean"}, {"in": "query", "name": "only_media", "type": "boolean"}, {"in": "query", "name": "max_id", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "gab-account-lookup": {"bodyParam": null, "bodyRequired": false, "id": "gab-account-lookup", "method": "GET", "params": [{"description": "Gab username without the leading @.", "in": "query", "name": "username", "required": true, "type": "string"}], "path": "/gab/account/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "username", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "gab-account-statuses": {"bodyParam": null, "bodyRequired": false, "id": "gab-account-statuses", "method": "GET", "params": [{"description": "Numeric Gab account id (from gab_account_lookup).", "in": "query", "name": "id", "required": true, "type": "string"}, {"description": "Return posts older than this id; pass next.max_id from the previous page.", "in": "query", "name": "max_id", "type": "string"}, {"description": "Only the account's pinned posts when true.", "in": "query", "name": "pinned", "type": "boolean"}, {"description": "Only posts with media attachments when true.", "in": "query", "name": "only_media", "type": "boolean"}, {"description": "Leave out replies when true.", "in": "query", "name": "exclude_replies", "type": "boolean"}], "path": "/gab/account/statuses", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "max_id", "type": "string"}, {"in": "query", "name": "pinned", "type": "boolean"}, {"in": "query", "name": "only_media", "type": "boolean"}, {"in": "query", "name": "exclude_replies", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "gab-business": {"bodyParam": null, "bodyRequired": false, "id": "gab-business", "method": "GET", "params": [{"description": "Numeric business id from gab_business_search or gab_business_browse.", "in": "query", "name": "id", "required": true, "type": "string"}], "path": "/gab/business", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "gab-business-browse": {"bodyParam": null, "bodyRequired": false, "id": "gab-business-browse", "method": "GET", "params": [], "path": "/gab/business/browse", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "gab-business-categories": {"bodyParam": null, "bodyRequired": false, "id": "gab-business-categories", "method": "GET", "params": [], "path": "/gab/business/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "gab-business-search": {"bodyParam": null, "bodyRequired": false, "id": "gab-business-search", "method": "GET", "params": [{"description": "Search text.", "in": "query", "name": "query", "type": "string"}, {"description": "Category id from gab_business_categories.", "in": "query", "name": "category_id", "type": "string"}, {"description": "Category slug from gab_business_categories.", "in": "query", "name": "category_slug", "type": "string"}, {"description": "1-based page of businesses; pass next.page from the previous page.", "in": "query", "maximum": 1000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/gab/business/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "type": "string"}, {"in": "query", "name": "category_id", "type": "string"}, {"in": "query", "name": "category_slug", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "gab-custom-emojis": {"bodyParam": null, "bodyRequired": false, "id": "gab-custom-emojis", "method": "GET", "params": [], "path": "/gab/custom-emojis", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "gab-explore": {"bodyParam": null, "bodyRequired": false, "id": "gab-explore", "method": "GET", "params": [{"description": "Feed order: hot, rising, or top posts of today, the week, month, year or all time. Default hot. Allowed values: hot, rising, top_today, top_weekly, top_monthly, top_yearly, top_all_time.", "enum": ["hot", "rising", "top_today", "top_weekly", "top_monthly", "top_yearly", "top_all_time"], "in": "query", "name": "sort_by", "type": "string"}, {"description": "1-based page of posts; pass next.page from the previous page.", "in": "query", "maximum": 1000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/gab/explore", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["hot", "rising", "top_today", "top_weekly", "top_monthly", "top_yearly", "top_all_time"], "in": "query", "name": "sort_by", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "gab-group": {"bodyParam": null, "bodyRequired": false, "id": "gab-group", "method": "GET", "params": [{"description": "Numeric group id.", "in": "query", "name": "id", "required": true, "type": "string"}], "path": "/gab/group", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "gab-group-categories": {"bodyParam": null, "bodyRequired": false, "id": "gab-group-categories", "method": "GET", "params": [], "path": "/gab/group/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "gab-group-pins": {"bodyParam": null, "bodyRequired": false, "id": "gab-group-pins", "method": "GET", "params": [{"description": "Numeric group id.", "in": "query", "name": "id", "required": true, "type": "string"}], "path": "/gab/group/pins", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "gab-group-timeline": {"bodyParam": null, "bodyRequired": false, "id": "gab-group-timeline", "method": "GET", "params": [{"description": "Numeric group id (from gab_groups_featured, gab_search or a post's group).", "in": "query", "name": "id", "required": true, "type": "string"}, {"description": "Feed order. Default newest. Allowed values: hot, newest, recent, rising, top_today, top_weekly, top_monthly, top_yearly, top_all_time.", "enum": ["hot", "newest", "recent", "rising", "top_today", "top_weekly", "top_monthly", "top_yearly", "top_all_time"], "in": "query", "name": "sort_by", "type": "string"}, {"description": "1-based page of posts; pass next.page from the previous page.", "in": "query", "maximum": 1000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/gab/group/timeline", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"enum": ["hot", "newest", "recent", "rising", "top_today", "top_weekly", "top_monthly", "top_yearly", "top_all_time"], "in": "query", "name": "sort_by", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "gab-groups-featured": {"bodyParam": null, "bodyRequired": false, "id": "gab-groups-featured", "method": "GET", "params": [], "path": "/gab/groups/featured", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "gab-links-timeline": {"bodyParam": null, "bodyRequired": false, "id": "gab-links-timeline", "method": "GET", "params": [{"description": "Feed order. Default hot. Allowed values: hot, newest, recent, top_today, top_weekly, top_monthly, top_yearly, top_all_time.", "enum": ["hot", "newest", "recent", "top_today", "top_weekly", "top_monthly", "top_yearly", "top_all_time"], "in": "query", "name": "sort_by", "type": "string"}, {"description": "1-based page of posts; pass next.page from the previous page.", "in": "query", "maximum": 1000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/gab/timeline/links", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["hot", "newest", "recent", "top_today", "top_weekly", "top_monthly", "top_yearly", "top_all_time"], "in": "query", "name": "sort_by", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "gab-marketplace-attributes": {"bodyParam": null, "bodyRequired": false, "id": "gab-marketplace-attributes", "method": "GET", "params": [], "path": "/gab/marketplace/attributes", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "gab-marketplace-browse": {"bodyParam": null, "bodyRequired": false, "id": "gab-marketplace-browse", "method": "GET", "params": [], "path": "/gab/marketplace/browse", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "gab-marketplace-categories": {"bodyParam": null, "bodyRequired": false, "id": "gab-marketplace-categories", "method": "GET", "params": [], "path": "/gab/marketplace/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "gab-marketplace-listing": {"bodyParam": null, "bodyRequired": false, "id": "gab-marketplace-listing", "method": "GET", "params": [{"description": "Numeric listing id from gab_marketplace_search.", "in": "query", "name": "id", "required": true, "type": "string"}], "path": "/gab/marketplace/listing", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "gab-marketplace-search": {"bodyParam": null, "bodyRequired": false, "id": "gab-marketplace-search", "method": "GET", "params": [{"description": "Search text.", "in": "query", "name": "query", "type": "string"}, {"description": "Category id from gab_marketplace_categories.", "in": "query", "name": "category_id", "type": "string"}, {"description": "Category slug from gab_marketplace_categories.", "in": "query", "name": "category_slug", "type": "string"}, {"description": "Minimum price.", "in": "query", "maximum": 100000000, "minimum": 0, "name": "price_min", "type": "integer"}, {"description": "Maximum price.", "in": "query", "maximum": 100000000, "minimum": 0, "name": "price_max", "type": "integer"}, {"description": "Listing order (default newest). Allowed values: newest, oldest, price-asc, price-desc.", "enum": ["newest", "oldest", "price-asc", "price-desc"], "in": "query", "name": "sort_by", "type": "string"}, {"description": "Only listings of this business.", "in": "query", "name": "business_id", "type": "string"}, {"description": "Only listings of this account.", "in": "query", "name": "account_id", "type": "string"}, {"description": "1-based page of listings; pass next.page from the previous page.", "in": "query", "maximum": 1000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/gab/marketplace/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "type": "string"}, {"in": "query", "name": "category_id", "type": "string"}, {"in": "query", "name": "category_slug", "type": "string"}, {"in": "query", "name": "price_min", "type": "integer"}, {"in": "query", "name": "price_max", "type": "integer"}, {"enum": ["newest", "oldest", "price-asc", "price-desc"], "in": "query", "name": "sort_by", "type": "string"}, {"in": "query", "name": "business_id", "type": "string"}, {"in": "query", "name": "account_id", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "gab-polls-timeline": {"bodyParam": null, "bodyRequired": false, "id": "gab-polls-timeline", "method": "GET", "params": [{"description": "Feed order. Default newest. Allowed values: hot, newest, recent, rising, most_votes, top_today, top_weekly, top_monthly, top_yearly, top_all_time.", "enum": ["hot", "newest", "recent", "rising", "most_votes", "top_today", "top_weekly", "top_monthly", "top_yearly", "top_all_time"], "in": "query", "name": "sort_by", "type": "string"}, {"description": "1-based page of posts; pass next.page from the previous page.", "in": "query", "maximum": 1000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/gab/timeline/polls", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["hot", "newest", "recent", "rising", "most_votes", "top_today", "top_weekly", "top_monthly", "top_yearly", "top_all_time"], "in": "query", "name": "sort_by", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "gab-popular": {"bodyParam": null, "bodyRequired": false, "id": "gab-popular", "method": "GET", "params": [], "path": "/gab/popular", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "gab-pro-timeline": {"bodyParam": null, "bodyRequired": false, "id": "gab-pro-timeline", "method": "GET", "params": [{"description": "Feed order: hot, newest, recent (latest comment activity) or top posts of a period. Default hot. Allowed values: hot, newest, recent, top_today, top_weekly, top_monthly, top_yearly, top_all_time.", "enum": ["hot", "newest", "recent", "top_today", "top_weekly", "top_monthly", "top_yearly", "top_all_time"], "in": "query", "name": "sort_by", "type": "string"}, {"description": "photos for photo posts only. Allowed values: photos.", "enum": ["photos"], "in": "query", "name": "media_type", "type": "string"}, {"description": "1-based page of posts; pass next.page from the previous page.", "in": "query", "maximum": 1000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/gab/timeline/pro", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["hot", "newest", "recent", "top_today", "top_weekly", "top_monthly", "top_yearly", "top_all_time"], "in": "query", "name": "sort_by", "type": "string"}, {"enum": ["photos"], "in": "query", "name": "media_type", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "gab-search": {"bodyParam": null, "bodyRequired": false, "id": "gab-search", "method": "GET", "params": [{"description": "Search text.", "in": "query", "name": "q", "required": true, "type": "string"}, {"description": "Result type (default top). Allowed values: top, account, group, status, link, feed, hashtag, business.", "enum": ["top", "account", "group", "status", "link", "feed", "hashtag", "business"], "in": "query", "name": "type", "type": "string"}, {"description": "Only verified accounts or groups when true.", "in": "query", "name": "only_verified", "type": "boolean"}, {"description": "1-based page of results; pass next.page from the previous page.", "in": "query", "maximum": 1000, "minimum": 1, "name": "page", "type": "integer"}], "path": "/gab/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"enum": ["top", "account", "group", "status", "link", "feed", "hashtag", "business"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "only_verified", "type": "boolean"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "gab-status": {"bodyParam": null, "bodyRequired": false, "id": "gab-status", "method": "GET", "params": [{"description": "Numeric Gab post id (from a timeline, profile or search result).", "in": "query", "name": "id", "required": true, "type": "string"}], "path": "/gab/status", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "gab-status-comments": {"bodyParam": null, "bodyRequired": false, "id": "gab-status-comments", "method": "GET", "params": [{"description": "Numeric Gab post id (from a timeline, profile or search result).", "in": "query", "name": "id", "required": true, "type": "string"}, {"description": "Comment order (upstream default oldest). Allowed values: oldest, newest, most-liked.", "enum": ["oldest", "newest", "most-liked"], "in": "query", "name": "sort_by", "type": "string"}, {"description": "Continue after this comment; pass next.max_id from the previous page.", "in": "query", "name": "max_id", "type": "string"}, {"description": "Return comments before this one; pass prev.min_id.", "in": "query", "name": "min_id", "type": "string"}], "path": "/gab/status/comments", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"enum": ["oldest", "newest", "most-liked"], "in": "query", "name": "sort_by", "type": "string"}, {"in": "query", "name": "max_id", "type": "string"}, {"in": "query", "name": "min_id", "type": "string"}], "security": ["ApiKeyAuth"]}, "gab-status-context": {"bodyParam": null, "bodyRequired": false, "id": "gab-status-context", "method": "GET", "params": [{"description": "Numeric Gab post id (from a timeline, profile or search result).", "in": "query", "name": "id", "required": true, "type": "string"}], "path": "/gab/status/context", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "gab-status-reblogged-by": {"bodyParam": null, "bodyRequired": false, "id": "gab-status-reblogged-by", "method": "GET", "params": [{"description": "Numeric Gab post id (from a timeline, profile or search result).", "in": "query", "name": "id", "required": true, "type": "string"}, {"description": "Continue after this account; pass next.max_id from the previous page.", "in": "query", "name": "max_id", "type": "string"}], "path": "/gab/status/reblogged-by", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "max_id", "type": "string"}], "security": ["ApiKeyAuth"]}, "gab-status-stats": {"bodyParam": null, "bodyRequired": false, "id": "gab-status-stats", "method": "GET", "params": [{"description": "Numeric Gab post id (from a timeline, profile or search result).", "in": "query", "name": "id", "required": true, "type": "string"}], "path": "/gab/status/stats", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "gab-status-thread": {"bodyParam": null, "bodyRequired": false, "id": "gab-status-thread", "method": "GET", "params": [{"description": "Numeric Gab post id (from a timeline, profile or search result).", "in": "query", "name": "id", "required": true, "type": "string"}, {"description": "1-based page of replies; pass next.page from the previous page.", "in": "query", "maximum": 1000, "minimum": 1, "name": "page", "type": "integer"}, {"description": "Reply order (upstream default oldest). Allowed values: oldest, newest, most-liked.", "enum": ["oldest", "newest", "most-liked"], "in": "query", "name": "sort_by", "type": "string"}], "path": "/gab/status/thread", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["oldest", "newest", "most-liked"], "in": "query", "name": "sort_by", "type": "string"}], "security": ["ApiKeyAuth"]}, "gab-suggested-accounts": {"bodyParam": null, "bodyRequired": false, "id": "gab-suggested-accounts", "method": "GET", "params": [], "path": "/gab/suggestions/verified", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "gab-video-timeline": {"bodyParam": null, "bodyRequired": false, "id": "gab-video-timeline", "method": "GET", "params": [{"description": "Feed order. Default newest. Allowed values: newest, top_today, top_weekly, top_monthly, top_yearly, top_all_time.", "enum": ["newest", "top_today", "top_weekly", "top_monthly", "top_yearly", "top_all_time"], "in": "query", "name": "sort_by", "type": "string"}, {"description": "clips for short vertical videos only. Allowed values: clips.", "enum": ["clips"], "in": "query", "name": "media_type", "type": "string"}, {"description": "Return posts older than this id; pass next.max_id from the previous page.", "in": "query", "name": "max_id", "type": "string"}], "path": "/gab/timeline/video", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["newest", "top_today", "top_weekly", "top_monthly", "top_yearly", "top_all_time"], "in": "query", "name": "sort_by", "type": "string"}, {"enum": ["clips"], "in": "query", "name": "media_type", "type": "string"}, {"in": "query", "name": "max_id", "type": "string"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["gab-account", "gab-account-feed", "gab-account-lookup", "gab-account-statuses", "gab-business", "gab-business-browse", "gab-business-categories", "gab-business-search", "gab-custom-emojis", "gab-explore", "gab-group", "gab-group-categories", "gab-group-pins", "gab-group-timeline", "gab-groups-featured", "gab-links-timeline", "gab-marketplace-attributes", "gab-marketplace-browse", "gab-marketplace-categories", "gab-marketplace-listing", "gab-marketplace-search", "gab-polls-timeline", "gab-popular", "gab-pro-timeline", "gab-search", "gab-status", "gab-status-comments", "gab-status-context", "gab-status-reblogged-by", "gab-status-stats", "gab-status-thread", "gab-suggested-accounts", "gab-video-timeline"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-gab-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('account') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('gab-account', params, response_type: response_type)
      end
      define_method('account_feed') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('gab-account-feed', params, response_type: response_type)
      end
      define_method('account_lookup') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('gab-account-lookup', params, response_type: response_type)
      end
      define_method('account_statuses') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('gab-account-statuses', params, response_type: response_type)
      end
      define_method('business') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('gab-business', params, response_type: response_type)
      end
      define_method('business_browse') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('gab-business-browse', params, response_type: response_type)
      end
      define_method('business_categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('gab-business-categories', params, response_type: response_type)
      end
      define_method('business_search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('gab-business-search', params, response_type: response_type)
      end
      define_method('custom_emojis') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('gab-custom-emojis', params, response_type: response_type)
      end
      define_method('explore') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('gab-explore', params, response_type: response_type)
      end
      define_method('group') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('gab-group', params, response_type: response_type)
      end
      define_method('group_categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('gab-group-categories', params, response_type: response_type)
      end
      define_method('group_pins') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('gab-group-pins', params, response_type: response_type)
      end
      define_method('group_timeline') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('gab-group-timeline', params, response_type: response_type)
      end
      define_method('groups_featured') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('gab-groups-featured', params, response_type: response_type)
      end
      define_method('marketplace_attributes') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('gab-marketplace-attributes', params, response_type: response_type)
      end
      define_method('marketplace_browse') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('gab-marketplace-browse', params, response_type: response_type)
      end
      define_method('marketplace_categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('gab-marketplace-categories', params, response_type: response_type)
      end
      define_method('marketplace_listing') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('gab-marketplace-listing', params, response_type: response_type)
      end
      define_method('marketplace_search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('gab-marketplace-search', params, response_type: response_type)
      end
      define_method('popular') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('gab-popular', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('gab-search', params, response_type: response_type)
      end
      define_method('status') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('gab-status', params, response_type: response_type)
      end
      define_method('status_comments') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('gab-status-comments', params, response_type: response_type)
      end
      define_method('status_context') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('gab-status-context', params, response_type: response_type)
      end
      define_method('status_reblogged_by') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('gab-status-reblogged-by', params, response_type: response_type)
      end
      define_method('status_stats') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('gab-status-stats', params, response_type: response_type)
      end
      define_method('status_thread') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('gab-status-thread', params, response_type: response_type)
      end
      define_method('suggested_accounts') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('gab-suggested-accounts', params, response_type: response_type)
      end
      define_method('links_timeline') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('gab-links-timeline', params, response_type: response_type)
      end
      define_method('polls_timeline') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('gab-polls-timeline', params, response_type: response_type)
      end
      define_method('pro_timeline') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('gab-pro-timeline', params, response_type: response_type)
      end
      define_method('video_timeline') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('gab-video-timeline', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
