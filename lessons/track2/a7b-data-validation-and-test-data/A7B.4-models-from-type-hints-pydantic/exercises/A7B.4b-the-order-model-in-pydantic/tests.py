"""Hidden tests for exercise A7B.4b, "The order model in Pydantic".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('BaseModel classes with constraints', static=True)
def test_basemodel_classes_with_constraints():
    assert code.count("(BaseModel)") >= 2, "define Item and Order as subclasses of BaseModel"
    assert "Field(" in code and "ge=" in code and "pattern=" in code, "use Field(...) constraints: pattern= for the sku and ge=/le= for the quantity"


@case('A field validator and a model validator', static=True)
def test_a_field_validator_and_a_model_validator():
    assert "@field_validator(" in code, "check the email with @field_validator(\"email\")"
    assert "@model_validator(" in code, "add a @model_validator(mode=\"after\") for the express limit"


@case('Unknown keys are forbidden', static=True)
def test_unknown_keys_are_forbidden():
    assert "extra=\"forbid\"" in code or "extra='forbid'" in code, "add model_config = ConfigDict(extra=\"forbid\") to both models"
