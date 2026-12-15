import { GabClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new GabClient({ apiKey });

  const explore = await client.explore({ page: 1 });
  console.log("explore", explore);
  const marketplaceCategories = await client.marketplaceCategories({  });
  console.log("marketplaceCategories", marketplaceCategories);
