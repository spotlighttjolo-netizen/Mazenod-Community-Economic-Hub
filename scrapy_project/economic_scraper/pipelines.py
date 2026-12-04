import hashlib
class ValidateOpportunityPipeline:
    def process_item(self, item, spider):
        item["title"] = (item.get("title") or "").strip()
        item["source_url"] = (item.get("source_url") or "").strip()
        item["content_hash"] = hashlib.sha256(
            (item["title"] + item["source_url"]).encode("utf-8")
        ).hexdigest()
        if not item["title"] or not item["source_url"]:
            raise ValueError("Opportunity requires a title and source URL")
        # Production: persist into a staging table, never auto-publish.
        return item
