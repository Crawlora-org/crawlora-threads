require "json"
require "net/http"
require "uri"

module Crawlora
  module Threads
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
      {"threads-post": {"bodyParam": null, "bodyRequired": false, "id": "threads-post", "method": "GET", "params": [{"description": "Threads username", "in": "path", "name": "username", "required": true, "type": "string", "x-example": "zuck"}, {"description": "Threads post code", "in": "path", "name": "code", "required": true, "type": "string", "x-example": "DakyAavlKLZ"}], "path": "/threads/post/{username}/{code}", "pathParams": ["username", "code"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "threads-post-replies": {"bodyParam": null, "bodyRequired": false, "id": "threads-post-replies", "method": "GET", "params": [{"description": "Threads username", "in": "path", "name": "username", "required": true, "type": "string", "x-example": "zuck"}, {"description": "Threads post code", "in": "path", "name": "code", "required": true, "type": "string", "x-example": "DakyAavlKLZ"}], "path": "/threads/post/{username}/{code}/replies", "pathParams": ["username", "code"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "threads-profile": {"bodyParam": null, "bodyRequired": false, "id": "threads-profile", "method": "GET", "params": [{"description": "Threads username", "in": "path", "name": "username", "required": true, "type": "string", "x-example": "zuck"}], "path": "/threads/profile/{username}", "pathParams": ["username"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "threads-profile-media": {"bodyParam": null, "bodyRequired": false, "id": "threads-profile-media", "method": "GET", "params": [{"description": "Threads username", "in": "path", "name": "username", "required": true, "type": "string", "x-example": "zuck"}], "path": "/threads/profile/{username}/media", "pathParams": ["username"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "threads-profile-posts": {"bodyParam": null, "bodyRequired": false, "id": "threads-profile-posts", "method": "GET", "params": [{"description": "Threads username", "in": "path", "name": "username", "required": true, "type": "string", "x-example": "zuck"}, {"description": "Opaque cursor returned by the previous response", "in": "query", "name": "cursor", "type": "string"}], "path": "/threads/profile/{username}/posts", "pathParams": ["username"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "threads-profile-replies": {"bodyParam": null, "bodyRequired": false, "id": "threads-profile-replies", "method": "GET", "params": [{"description": "Threads username", "in": "path", "name": "username", "required": true, "type": "string", "x-example": "zuck"}], "path": "/threads/profile/{username}/replies", "pathParams": ["username"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "threads-profile-reposts": {"bodyParam": null, "bodyRequired": false, "id": "threads-profile-reposts", "method": "GET", "params": [{"description": "Threads username", "in": "path", "name": "username", "required": true, "type": "string", "x-example": "zuck"}], "path": "/threads/profile/{username}/reposts", "pathParams": ["username"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "threads-profile-topics": {"bodyParam": null, "bodyRequired": false, "id": "threads-profile-topics", "method": "GET", "params": [{"description": "Threads username", "in": "path", "name": "username", "required": true, "type": "string", "x-example": "zuck"}], "path": "/threads/profile/{username}/topics", "pathParams": ["username"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "threads-search": {"bodyParam": null, "bodyRequired": false, "id": "threads-search", "method": "GET", "params": [{"description": "Search query (1-100 characters)", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "openai"}, {"description": "Result order; defaults to top", "enum": ["top", "recent"], "in": "query", "name": "sort", "type": "string"}], "path": "/threads/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"enum": ["top", "recent"], "in": "query", "name": "sort", "type": "string"}], "security": ["ApiKeyAuth"]}, "threads-topic-search": {"bodyParam": null, "bodyRequired": false, "id": "threads-topic-search", "method": "GET", "params": [{"description": "Canonical topic query from a profile topic's `name` or a post topic's `search_query`", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "aithreads"}, {"description": "Numeric Threads topic tag id", "in": "query", "name": "tag_id", "required": true, "type": "string", "x-example": "18399895213044171"}], "path": "/threads/search/topics", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "tag_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["threads-post", "threads-post-replies", "threads-profile", "threads-profile-media", "threads-profile-posts", "threads-profile-replies", "threads-profile-reposts", "threads-profile-topics", "threads-search", "threads-topic-search"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-threads-ruby/0.1.0", transport: nil)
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

            define_method('post') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('threads-post', params, response_type: response_type)
      end
      define_method('post_replies') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('threads-post-replies', params, response_type: response_type)
      end
      define_method('profile') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('threads-profile', params, response_type: response_type)
      end
      define_method('profile_media') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('threads-profile-media', params, response_type: response_type)
      end
      define_method('profile_posts') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('threads-profile-posts', params, response_type: response_type)
      end
      define_method('profile_replies') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('threads-profile-replies', params, response_type: response_type)
      end
      define_method('profile_reposts') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('threads-profile-reposts', params, response_type: response_type)
      end
      define_method('profile_topics') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('threads-profile-topics', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('threads-search', params, response_type: response_type)
      end
      define_method('topic_search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('threads-topic-search', params, response_type: response_type)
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
