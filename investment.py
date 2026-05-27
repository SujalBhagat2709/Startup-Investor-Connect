from startup import Startup

def show_interest(
    startup,
    investor_name
):

    startup.add_investor(
        investor_name
    )

    return (
        f"{investor_name} "
        f"interested in "
        f"{startup.name}"
    )


if __name__ == "__main__":

    startup = Startup(
        "EduTechAI",
        "Sujal",
        500000
    )

    print(
        show_interest(
            startup,
            "Rahul Ventures"
        )
    )

    print(
        startup.interested_investors
    )