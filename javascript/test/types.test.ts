import { GabClient } from "../src/index.js";

const client = new GabClient({ apiKey: "test-key" });
void client.account({"id": "sample"});
void client.request("gab-account", {"id": "sample"});
const streamResponse: Promise<Response> = client.request("gab-account", {"id": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("gab-account", {"id": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.account({"id": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("gab-account", {"id": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("gab-account", {"id": "sample"}, { responseType: "text" });
void rawText;


void client.businessBrowse();
void client.request("gab-business-browse");
// @ts-expect-error The selected operation requires its documented params.
void client.account();
