require_relative "lib/crawlora/threads/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-threads"
  spec.version = Crawlora::Threads::VERSION
  spec.summary = "Threads API client for Crawlora (10 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Threads API. Access public post details, replies, profiles and activity, and post and topic search. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=threads-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-threads", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-threads/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
