"""Example usage for pii-masker-gpt.

This example demonstrates a complete advanced LLM workflow with multiple PII:
1. User provides a prompt with multiple addresses, emails, and phone numbers
2. Mask the prompt before sending to LLM
3. LLM processes the masked prompt
4. Unmask the response to restore original context

Demonstrates consistent placeholder mapping across repeated values.

"""
from pii_masker import mask, unmask


def main() -> None:
    # Step 1: User prompt with multiple PII of same types (8+ lines)
    original_prompt = """Please help me coordinate between my two offices. I work at 123 Main Street, Boston, MA 02118 and also at 456 Oak Avenue, New York, NY 10001.
For the Boston office, contact me at john.doe@example.com or (415) 555-4321.
For the New York office, use jane.smith@example.com or (212) 555-6789.
I need to discuss relocation of our primary office from 123 Main Street, Boston, MA 02118 to 456 Oak Avenue, New York, NY 10001.
Please include transition details and ensure all team members at both locations are notified.
Also, backup contact for Boston is john.doe@example.com if primary line is unavailable.
Ensure all responses reference the correct office before implementation."""

    print("=" * 80)
    print("STEP 1: Original User Prompt (with Multiple PII of Same Types)")
    print("=" * 80)
    print(original_prompt)
    print()

    # Step 2: Mask the prompt
    masked_result = mask(original_prompt)
    masked_prompt = masked_result["masked_text"]
    mapping = masked_result["mapping"]

    print("=" * 80)
    print("STEP 2: Masked Prompt (safe to send to LLM)")
    print("=" * 80)
    print(masked_prompt)
    print()
    print("Mapping saved locally (notice consistent placeholder reuse):")
    print(mapping)
    print()

    # Step 3: Simulate LLM response with masked placeholders
    # In real usage, this would be the response from the LLM API
    llm_response = """Certainly! Here's a coordinated transition plan:

For [ADDRESS1] (Boston):
- Notify all staff at [ADDRESS1] of the transition
- Primary contact: [EMAIL1] or [PHONE1]
- Backup contact: [EMAIL1]

For [ADDRESS2] (New York):
- Establish new operations at [ADDRESS2]
- Primary contact: [EMAIL2] or [PHONE2]
- Ensure infrastructure at [ADDRESS2] is ready

Transition Timeline:
- Week 1: Communicate with staff at [ADDRESS1] and [ADDRESS2]
- Week 2-3: Begin relocation from [ADDRESS1] to [ADDRESS2]
- Week 4: Finalize all operations at [ADDRESS2]

All confirmations should be sent to [EMAIL1] and [EMAIL2]."""

    print("=" * 80)
    print("STEP 3: LLM Response (with masked placeholders)")
    print("=" * 80)
    print(llm_response)
    print()

    # Step 4: Unmask the response
    unmasked_response = unmask(llm_response, mapping)

    print("=" * 80)
    print("STEP 4: Unmasked Response (original PII restored locally)")
    print("=" * 80)
    print(unmasked_response)
    print()


if __name__ == "__main__":
    main()
