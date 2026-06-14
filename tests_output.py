def test_output_not_empty(response):
    """
    Verify the model produced a response.
    """
    assert isinstance(response, str)
    assert len(response.strip()) > 0


def test_output_contains_reasoning(response):
    """
    Verify the response contains some task-relevant reasoning.
    """
    keywords = [
        "quote",
        "deposit",
        "invoice",
        "delivery",
        "appointment",
        "payment",
        "shipment",
        "balance",
        "project"
    ]

    matches = sum(
        keyword in response.lower()
        for keyword in keywords
    )

    assert matches >= 2


def test_output_has_sufficient_length(response):
    """
    Prevent extremely short responses.
    """
    assert len(response.split()) >= 30


def run_all_tests(response):
    test_output_not_empty(response)
    test_output_contains_reasoning(response)
    test_output_has_sufficient_length(response)
    return True


if __name__ == "__main__":
    sample_response = """
    The active upholstery quote was reviewed alongside deposit,
    shipment, invoice, and project records. The deposit payment
    was confirmed, delivery records were reconciled, and
    outstanding obligations were identified using multiple
    supporting documents.
    """

    assert run_all_tests(sample_response)
    print("PASS")