import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class ThreadsClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-threads-js/0.1.0" });
    this["post"] = (...args) => this.request("threads-post", ...args);
    this["postReplies"] = (...args) => this.request("threads-post-replies", ...args);
    this["profile"] = (...args) => this.request("threads-profile", ...args);
    this["profileMedia"] = (...args) => this.request("threads-profile-media", ...args);
    this["profilePosts"] = (...args) => this.request("threads-profile-posts", ...args);
    this["profileReplies"] = (...args) => this.request("threads-profile-replies", ...args);
    this["profileReposts"] = (...args) => this.request("threads-profile-reposts", ...args);
    this["profileTopics"] = (...args) => this.request("threads-profile-topics", ...args);
    this["search"] = (...args) => this.request("threads-search", ...args);
    this["topicSearch"] = (...args) => this.request("threads-topic-search", ...args);
  }
}

export { ThreadsClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default ThreadsClient;
