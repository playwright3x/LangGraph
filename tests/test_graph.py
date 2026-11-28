from graph import app


def test_billing_question():

    result=app.invoke(
    {
        "question":
        "My credit card payment failed"
    })


    assert (
        result["category"]
        in
        ["billing","billing\n"]
    )