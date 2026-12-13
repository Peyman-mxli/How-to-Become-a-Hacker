# LLM fundamentals

A language model learns statistical relationships from training data. At inference time text is tokenized, model computes next-token probabilities and decoding selects output. Parameters are learned weights; 3B means roughly three billion parameters. Context includes system/user messages and generated tokens. Larger context may require more memory; advertised maximum is not a recommended default. Temperature affects sampling diversity, not factual accuracy. Instruct models are adapted for following instructions; base models primarily continue text. Models can hallucinate, cannot reliably know live time without supplied context/tools, and are not authoritative security scanners.

```mermaid
flowchart LR
 A[Prompt] --> B[Tokenizer]
 B --> C[Model inference]
 C --> D[Token sampling]
 D --> E[Text]
```

Practice: compare a synthetic HTTP explanation at low and higher temperature, keeping model and context fixed. Record outputs, independently check facts and do not infer quality from one result. Training changes weights; fine-tuning adapts weights/adapters; RAG supplies retrieved context; prompting changes input. These are distinct. No inference performed.
