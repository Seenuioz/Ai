import wikipedia

class WikiService:
    """
    Fetches travel-related data from Wikipedia
    """

    def __init__(self):
        wikipedia.set_lang("en")

    def search_place(self, query: str) -> str:
        """
        Search Wikipedia for a place summary
        """
        try:
            results = wikipedia.search(query)

            if not results:
                return "No results found."

            page = wikipedia.page(results[0])
            return page.summary[:500]

        except wikipedia.exceptions.DisambiguationError as e:
            return f"Too many results: {e.options[:5]}"

        except Exception as e:
            return f"Wiki error: {str(e)}"

    def get_top_places(self, city: str):
        """
        Return popular attractions
        """
        try:
            results = wikipedia.search(f"{city} tourist attractions")
            return results[:5]

        except Exception as e:
            return []


wiki_service = WikiService()


if __name__ == "__main__":
    print(wiki_service.search_place("Goa"))