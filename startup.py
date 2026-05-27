class Startup:

    def __init__(
        self,
        name,
        founder,
        funding_goal
    ):

        self.name = name
        self.founder = founder
        self.funding_goal = funding_goal
        self.interested_investors = []

    def add_investor(self, investor):

        self.interested_investors.append(
            investor
        )


if __name__ == "__main__":

    startup = Startup(
        "EduTechAI",
        "Sujal",
        500000
    )

    print(startup.name)