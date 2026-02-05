from crewai.tools import BaseTool

from pydantic import Field

from langchain_community.tools import DuckDuckGoSearchRun

class SearchTool(BaseTool):
    name: str = "Search"
    description: str  = "Used to search online for current information on an industry"
    search: DuckDuckGoSearchRun = Field(default_factory=DuckDuckGoSearchRun)

    def _run(self, query: str) -> str:
        """Used to query a search engine for industry policy

        Args:
            query (str): Best query to get relevant industry policies for an industry.

        Returns:
            str: The query results.
        """

        try:
            return self.search.run(query)
        except Exception as e:
            return f"An error occured while performing search: {str(e)}"





