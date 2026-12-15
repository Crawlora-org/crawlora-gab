require_relative "lib/crawlora/gab/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-gab"
  spec.version = Crawlora::Gab::VERSION
  spec.summary = "Gab API client for Crawlora (33 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Gab API. Access public profiles, posts, groups, timelines, business listings, and marketplace listings. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=gab-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-gab", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-gab/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
