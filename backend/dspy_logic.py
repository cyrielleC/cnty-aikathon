import dspy

class GenerateSearchQuery(dspy.Signature):
    """Generate a search query to find weak risk signals for a given address."""

    address = dspy.InputField(desc="The physical address to search for.")
    query = dspy.OutputField(desc="A concise search engine query.")

class QualifyRisk(dspy.Signature):
    """Classify if the search result snippet contains a weak risk signal for the address, based on the template's instruction."""

    address = dspy.InputField(desc="The address being investigated.")
    template_instruction = dspy.InputField(desc="The instruction for what kind of risk to look for.")
    search_result_snippet = dspy.InputField(desc="The snippet from a search engine result.")

    risk_qualification = dspy.OutputField(
        desc="A single word: 'Risk' or 'NoRisk'."
    )
    risk_summary = dspy.OutputField(
        desc="A brief explanation for the qualification (1-2 sentences), explaining why it is or is not a risk according to the instruction."
    )

class RiskAnalysisModule(dspy.Module):
    """A DSPy module to analyze risks for a given address."""
    def __init__(self):
        super().__init__()
        # The module now only contains the qualifier, as query generation is template-based.
        self.risk_qualifier = dspy.Predict(QualifyRisk)

    def forward(self, address, template_instruction, search_result_snippet):
        # Qualify a single search result snippet.
        return self.risk_qualifier(
            address=address,
            template_instruction=template_instruction,
            search_result_snippet=search_result_snippet
        )
