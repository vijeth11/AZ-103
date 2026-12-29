## Explore the model catalog

### What is the Foundry Model Catalog

The Microsoft Foundry Model Catalog is a centralized platform for discovering, comparing, and selecting AI models from different providers.

It provides:

- Models from Microsoft, OpenAI, Meta, Mistral, Anthropic, and other providers.
- Model information such as capabilities, benchmarks, and deployment options.
- Search and filtering to identify suitable models### Exam tip: Model Catalog = Discover and compar
  e ### els before deployme
  nt.

### Two Categories of Models

| Category                                   | Description                                                              | Billing                                 |
| ------------------------------------------ | ------------------------------------------------------------------------ | --------------------------------------- |
| Foundry Models sold directly by Azure      | Models offered through Azure, including Azure OpenAI and other providers | Billed through Azure subscription       |
| Foundry Models from partners and community | Models provided by trusted partners and community contributors           | Provider-specific licensing and pricing |

Remember: Not every model in the catalog has the same billing or licensing arrangement.

### How to Find Models in the Catalog

You can search models by keyword or filter them using the following attributes.

| Filter              | Purpose                                                           |
| ------------------- | ----------------------------------------------------------------- |
| Collection          | Group models by catalog collection, such as Azure or Hugging Face |
| Capabilities        | Filter by reasoning, tool calling, or multimodal support          |
| Source              | Filter by model provider                                          |
| Inference tasks     | Filter by text generation, translation, image generation, etc.    |
| Fine-tuning methods | Find models supporting specific customization techniques          |
| Industry            | Find models specialized for particular industries                 |

Each model has a Model Card, which provides:

- Model provider
- Capabilities
- Benchmark metrics
- Responsible AI considerations
- Deployment options

Exam tip: When selecting a model, review its model card to understand whether it meets your application's requirements.

### Large Language Models (LLMs) vs. Small Language Models (SLMs)

This is an important distinction for AI-103.

| Feature                    | LLM                               | SLM                                         |
| -------------------------- | --------------------------------- | ------------------------------------------- |
| Size                       | Larger                            | Smaller                                     |
| Reasoning                  | Suitable for complex reasoning    | Suitable for common NLP tasks               |
| Computational requirements | Higher                            | Lower                                       |
| Cost                       | Generally higher                  | Generally lower                             |
| Speed                      | Depends on model and deployment   | Often optimized for efficiency              |
| Best suited for            | Complex AI applications           | Lightweight and cost-sensitive applications |
| Examples                   | GPT-5, Mistral Large, Llama 3 70B | Phi-4, Llama 3 8B                           |

When to choose an LLM:

- Complex reasoning
- Advanced content generation
- Extensive context understanding

When to choose an SLM:

- Lower computational cost
- Faster, lightweight processing
- Edge-device applications
- Common NLP tasks

Exam tip: If the scenario prioritizes efficiency and cost over complex reasoning, consider an SLM.

### Chat Completion Models vs. Reasoning Models

| Chat Completion Models                   | Reasoning Models                                   |
| ---------------------------------------- | -------------------------------------------------- |
| Generate contextually relevant responses | Focus on complex problem-solving                   |
| Suitable for conversations               | Suitable for advanced reasoning                    |
| Used in chatbots and content generation  | Used in mathematics, coding, science, and planning |

Example:

Customer support chatbot → Chat completion model
Complex mathematical problem-solving → Reasoning model

Remember: Reasoning models are particularly useful for tasks requiring multiple logical steps.

### Specialized AI Models

The Foundry catalog includes models designed for specific tasks.

| Model type       | Purpose                             | Examples                                       |
| ---------------- | ----------------------------------- | ---------------------------------------------- |
| Embedding        | Convert text into numerical vectors | text-embedding-3-large, text-embedding-3-small |
| Image Generation | Generate images from text           | GPT-image-1                                    |
| Video Generation | Generate videos from text           | Sora 2                                         |
| Image Analysis   | Understand images and text          | GPT-4.1                                        |
| Text-to-Speech   | Convert text into audio             | GPT-4o-tts                                     |
| Speech-to-Text   | Convert spoken audio into text      | GPT-4o-transcribe                              |

Exam tip: Choose the model based on the required inference task rather than assuming a general-purpose LLM is suitable for everything.

### Embedding Models and RAG

Embedding models convert text into numerical representations called vectors.

These vectors capture semantic meaning and enable applications to identify related information.

Common uses:

- Semantic search
- Recommendation systems
- Retrieval-Augmented Generation (RAG)

Simple example:

A user asks, "How can I reset my password?"

An embedding-based search system can retrieve a document titled "Account Recovery Instructions" because the meanings are related, even though the exact words differ.

Remember:

- Embedding model: Converts text into vectors.
- Semantic search: Finds information based on meaning.
- RAG: Retrieves relevant information to provide context for generative AI responses.

### Regional and Domain-Specific Models

Some models are optimized for specific:

- Languages
- Geographic regions
- Industries
- Specialized datasets

Examples include models trained on:

- Medical literature
- Legal documents
- Language-specific datasets

Exam tip: If your application requires specialized industry knowledge or language support, consider a domain-specific model.

### AI-103 Scenario-Based Revision

| Scenario | Recommended model type |
| -------- | ---------------------- |
| Build an advanced AI assistant requiring complex reasoning | LLM / Reasoning model |
| Build a low-cost chatbot for simple tasks | SLM |
| Build a conversational chatbot | Chat completion model |
| Solve complex mathematical problems | Reasoning model |
| Implement semantic search | Embedding model |
| Build a RAG application | Embedding model + Generative AI model |
| Generate marketing images | Image generation model |
| Generate videos from prompts | Video generation model |
| Analyze uploaded images | Multimodal image analysis model |
| Convert audio recordings into text | Speech-to-text model |
| Convert text responses into speech | Text-to-speech model |
| Build an AI application for a specialized industry | Domain-specific model |


