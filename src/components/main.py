from crew import ResearchCrew


def run(industry):
    """Run the crew"""

    inputs = {
        "industry": industry
    }

    return ResearchCrew().crew().kickoff(inputs=inputs)


if __name__ == "__main__":
    run(industry="Telecommunications")


