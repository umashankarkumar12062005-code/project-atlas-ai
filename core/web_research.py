import json
import urllib.parse
import urllib.request


class WebResearch:
    def __init__(self):
        self.search_url = "https://api.duckduckgo.com/"

    def search(self, query):
        if not query or not query.strip():
            return {"error": "Search query is empty."}

        params = urllib.parse.urlencode({
            "q": query,
            "format": "json",
            "no_html": 1,
            "skip_disambig": 1
        })

        url = self.search_url + "?" + params

        request = urllib.request.Request(
            url,
            headers={"User-Agent": "ATLAS-AI/1.0"}
        )

        try:
            with urllib.request.urlopen(
                request, timeout=20
            ) as response:
                data = json.loads(
                    response.read().decode("utf-8")
                )

            results = []

            for item in data.get("RelatedTopics", []):
                if "Text" in item and "FirstURL" in item:
                    results.append({
                        "title": item["Text"],
                        "url": item["FirstURL"]
                    })

            return {
                "query": query,
                "abstract": data.get("AbstractText", ""),
                "source": data.get("AbstractURL", ""),
                "results": results[:10]
            }

        except Exception as error:
            return {"error": str(error)}