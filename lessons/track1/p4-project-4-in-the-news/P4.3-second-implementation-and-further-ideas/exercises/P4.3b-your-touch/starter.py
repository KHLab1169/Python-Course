from news_agent import NewsAgent


class FilteredNewsAgent(NewsAgent):
    def __init__(self, keywords):
        super().__init__()
        self.keywords = keywords
