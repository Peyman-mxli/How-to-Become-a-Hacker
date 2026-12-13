"""Optional local inference demo; never executes generated text."""
import argparse
import lmstudio as lms

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("model_id", help="Exact local LM Studio model identifier")
    args = parser.parse_args()
    model = lms.llm(args.model_id)
    result = model.respond(
        "Explain the purpose of an authorized cybersecurity training lab in two sentences.",
        config={"temperature": 0.2, "maxTokens": 128},
    )
    print(result.content)

if __name__ == "__main__":
    main()
