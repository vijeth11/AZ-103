## What is AI?

### What is Artificial Intelligence

Artificial Intelligence enables software applications to perform tasks that resemble human intelligence.

Modern AI systems use machine learning models trained on large amounts of data to:

- Interpret different types of input.
- Understand semantic relationships.
- Reason over information.
- Generate responses.
- Make predictions.

Remember: AI is the broader concept. Machine learning is a key technology used to build modern AI solutions.

### Five major AI capabilities

This is the most important section to remember from the page.

| AI capability                     | Purpose                                                                                                                                                           | Example                                                                                                                  |
| --------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------ |
| Generative AI & Agents            | Generate content and automate tasks                                                                                                                               | AI chatbot, AI assistant                                                                                                 |
| Natural Language Processing (NLP) | Use of statistical and semantic models to make sense of language in text source using NLP techniques built on term-frequency algorithms, and task-specific models | text classification, summarization, Sentiment analysis (understanding the tone wheather its positive, negative, neutral) |
| Computer Speech                   | Recognize and generate speech in more natural tone and handle complex conversations, background noice, accent and multi-language                                  | Speech-to-text, translation by synthesising sppech from text                                                             |
| Computer Vision                   | Analyze images and videos                                                                                                                                         | Product identification                                                                                                   |
| Information Extraction            | Extract structured information from content                                                                                                                       | Invoice and receipt processing                                                                                           |

## Microsoft Foundry

### What is Foundry?

Microsoft Foundry is a platform for developing, deploying, and managing AI applications on Microsoft Azure.

It provides two main development interfaces:

- **Microsoft Foundry portal :-** Web-based graphical interface for developing and managing AI solutions

- **Microsoft Foundry SDK :-** Programmatically create and manage AI solutions

Key points:

- Centralizes AI development resources.
- Helps organize models, agents, tools, and knowledge.
- Simplifies AI application development.
- Recommended for most AI solutions beyond simple applications.

### Microsoft Foundry Architecture

#### Foundry Resource

- An Azure resource that provides compute, data storage, AI tools, and other services.
- Can contain multiple projects.
- One project can be designated as the default.

#### Foundry Project

- A workspace for managing AI application assets.
- Each project belongs to exactly one Foundry resource.
- Contains connections, models, agents, tools, and knowledge integrations.

#### Simple example:

Suppose you're building an enterprise AI chatbot.

- Foundry Resource: company-ai-resource
- Project 1: customer-support-agent
- Project 2: hr-assistant
- Project 3: document-analysis

All three projects can share the same parent Foundry resource.

**Remember: One Foundry resource → Multiple projects. Each project → One parent resource.**

### Four Important Components of a Foundry Project

| Component | Purpose                                                 | Example                      |
| --------- | ------------------------------------------------------- | ---------------------------- |
| Models    | Provide AI reasoning and generation capabilities        | GPT-based LLM                |
| Agents    | Combine LLMs, instructions, and tools to automate tasks | Customer support agent       |
| Tools     | Enable agents to perform additional operations          | Web search, code interpreter |
| Knowledge | Provide contextual information from external data       | Company policy documents     |

#### **Models**

Foundry Models provides a catalog of models.
Includes models from Microsoft, OpenAI, and other providers.
Developers can deploy and interact with models.

Two important endpoints:

**1. Project Endpoint (Foundry Endpoint)**

- Uses **Microsoft Foundry APIs and SDKs**.
- Provides access to Foundry project capabilities, including:
  - Models
  - Agents (Foundry Agent Service)
  - Tools (MCP, web search, code interpreter)
  - Project configurations
- **Best suited for:** Building agentic AI applications, managing agents, and integrating tools and knowledge sources.

**2. Azure OpenAI Endpoint**

- Uses **OpenAI-compatible APIs and SDKs**.
- Provides access to supported deployed AI models in Microsoft Foundry.
- Supports both **OpenAI models and compatible non-OpenAI models**, such as DeepSeek and Llama.
- Enables developers to send prompts, generate responses, and integrate models into applications.
- **Best suited for:** Direct model inference, chatbot development, text generation, and applications using OpenAI-compatible APIs.

Exam tip: Know the distinction between the project endpoint and Azure OpenAI endpoint. below is sample examples

| Requirement                        | Preferred endpoint    |
| ---------------------------------- | --------------------- |
| Build and manage AI agents         | Project endpoint      |
| Integrate MCP tools with agents    | Project endpoint      |
| Manage Foundry project assets      | Project endpoint      |
| Call a deployed LLM directly       | Azure OpenAI endpoint |
| Use OpenAI SDK for model inference | Azure OpenAI endpoint |

#### **Agents**

An AI agent combines three main components:

Agent = LLM + Instructions + Tools

- LLM: Provides reasoning and language-generation capabilities.
- Instructions: Define agent behavior and responsibilities.
- Tools: Allow the agent to interact with other systems.

Agents are developed and consumed using Microsoft Foundry Agent Service through the project endpoint.

#### **Tools**

Tools extend the capabilities of AI agents.

Examples:

- Web search
- Code interpreter
- Custom tools
- Third-party tools
- Model Context Protocol (MCP) connections

Microsoft Foundry Tools also provides AI services for:

- Text analysis
- Speech recognition and synthesis
- Translation
- Content understanding

#### **Knowledge**

Knowledge provides additional context to agents.

For example, an HR agent can use company policy documents to answer employee questions.

Foundry IQ simplifies knowledge integration by providing a centralized, MCP-based knowledge connection.

Remember: Knowledge provides information; tools provide capabilities.

### Microsoft Foundry Portal

The Foundry portal is a web interface for managing AI projects.

<img src="../Developing Generative AI Apps in Azure/images/foundry-portal.png">

Developers can use it to:

- Find, compare, deploy, and test AI models.
- Create and test AI agents.
- Configure MCP tool connections.
- Connect knowledge sources using Foundry IQ.
- Explore Microsoft Foundry Tools.
- Manage resources and user access.
- Retrieve endpoints and API keys.

Exam scenario: You need to visually compare and test different AI models before deployment.

Answer: Microsoft Foundry portal.

### Microsoft Foundry SDK

The SDK enables developers to manage Foundry resources programmatically.

Important uses:

- Create and manage project assets.
- Automate development operations.
- Integrate AI resource management into scripts.
- Automate operations through CI/CD pipelines.

Example:

Your DevOps pipeline needs to automate AI model and project management.

Answer: Use Microsoft Foundry SDK.

### AI-103 Scenario-Based Revision

| Scenario                                               | Correct concept       |
| ------------------------------------------------------ | --------------------- |
| Need a workspace to organize AI assets                 | Foundry Project       |
| Need an Azure resource supporting multiple AI projects | Foundry Resource      |
| Need to deploy an LLM                                  | Foundry Models        |
| Need an AI assistant that can perform tasks            | Foundry Agent Service |
| Need to connect custom external tools                  | MCP                   |
| Need centralized knowledge integration                 | Foundry IQ            |
| Need speech recognition or translation                 | Foundry Tools         |
| Need visual AI development                             | Foundry Portal        |
| Need automated project management through CI/CD        | Foundry SDK           |
| Need to interact with agents programmatically          | Project Endpoint      |

### Last-Minute Exam Notes

Memorize these 10 important points:

- Microsoft Foundry: Azure platform for AI application development.
- Foundry Resource: Parent Azure resource that supports one or more projects.
- Foundry Project: Organizes models, agents, tools, and knowledge.
- Foundry Models: Catalog for discovering and deploying AI models.
- AI Agent: LLM + Instructions + Tools.
- Foundry Agent Service: Used to develop and consume AI agents.
- MCP: Connects agents to custom and third-party tools.
- Foundry IQ: Centralized MCP-based knowledge integration.
- Foundry Portal: Visual interface for AI development.
- Foundry SDK: Programmatic management and CI/CD automation.

## Foundary Tools

### What are Microsoft Foundry Tools?

Foundry Tools are prebuilt AI models and APIs provided by Microsoft Foundry for performing common AI tasks.

Instead of building and training your own AI models, you can directly integrate these services into applications.

Key benefits:

- Prebuilt AI capabilities.
- No need to train a model from scratch for common tasks.
- Can provide more predictable results than relying entirely on generative AI agents.
- Can be more cost-effective for specific AI tasks.
- Accessible through APIs and SDKs.

Example:

Suppose you're building an application that analyzes customer feedback.

Instead of using a generative AI model to determine whether feedback is positive or negative, you can use Azure Language's sentiment analysis API.

Exam tip: For common, well-defined AI tasks, consider a specialized Foundry Tool instead of a general-purpose LLM.

### Five Important Foundry Tools

| Foundry Tool                | Purpose                                | Common use cases                                              |
| :-------------------------- | :------------------------------------- | :------------------------------------------------------------ |
| Azure Language              | Analyze natural-language text          | Sentiment analysis, entity extraction, summarization          |
| Azure Speech                | Process spoken language                | Speech-to-text, text-to-speech, real-time speech              |
| Azure Translator            | Translate text between languages       | Multilingual applications                                     |
| Azure Document Intelligence | Extract structured data from documents | Invoice, receipt, and form processing                         |
| Azure Content Understanding | Analyze multimodal content             | Extract information from documents, images, videos, and audio |

### Understanding Each Tool

#### **Azure Language**

Provides APIs and models for understanding and analyzing text.

Important capabilities:

- Entity extraction: Identify information such as names, places, and organizations.
- Sentiment analysis: Determine whether text expresses positive, negative, or neutral sentiment.
- Summarization: Generate concise summaries of text.
- Conversational language understanding: Build applications that interpret user language.
- Question answering: Build solutions that answer questions.

Example: Analyze thousands of customer reviews to identify customer sentiment.

Exam keyword: Text analysis → Azure Language.

#### **Azure Speech**

Provides APIs for processing spoken language.

Important capabilities:

- Speech-to-text (STT): Convert audio into text.
- Text-to-speech (TTS): Convert text into synthesized speech.
- Real-time speech: Enable live voice interactions.

Example: Build a voice assistant that listens to user questions and responds through speech.

Exam keyword: Voice, audio transcription, speech synthesis → Azure Speech.

#### **Azure Translator**

Provides AI-powered text translation between languages.

Example: Build a multilingual customer support application that translates messages between English and Hindi.

Exam keyword: Text translation → Azure Translator.

#### **Azure Document Intelligence**

Extracts structured information from documents using prebuilt or custom models.

Important capabilities:

- Extract fields from invoices.
- Process receipts.
- Analyze forms.
- Use custom models for specialized documents.

Example:

An invoice-processing application extracts:

- Invoice number
- Invoice date
- Vendor details
- Total amount

Exam keyword: Structured field extraction from documents → Azure Document Intelligence.

#### **Azure Content Understanding**

Provides multimodal content analysis.

It can extract information from:

- Documents
- Images
- Videos
- Audio streams

Example: Build an application that analyzes recorded customer support calls and extracts relevant information.

Exam keyword: Multimodal information extraction → Azure Content Understanding.

#### **Azure Document Intelligence vs. Azure Content Understanding**

This distinction is worth remembering for scenario-based questions.

| Azure Document Intelligence             | Azure Content Understanding                                   |
| :-------------------------------------- | :------------------------------------------------------------ |
| Focuses on documents                    | Supports multiple content types                               |
| Extracts fields from forms and invoices | Extracts information from documents, images, video, and audio |
| Supports prebuilt and custom models     | Provides multimodal content analysis                          |
| Example: Extract invoice totals         | Example: Analyze information across audio and documents       |

Exam tip:

- Extract structured fields from invoices → Document Intelligence
- Extract information across multiple media types → Content Understanding

Both services can process documents, so consider the complete scenario rather than just the input format.

#### \*\*How Developers Access Foundry Tools

Foundry Tools are accessed using tool-specific endpoints and SDKs.

The general integration process is:

- Create or use a Microsoft Foundry resource.
- Identify the required Foundry Tool.
- Obtain its tool-specific endpoint.
- Authenticate using a project authentication key or token-based authentication.
- Call the tool-specific API or SDK from your application.

| Endpoint                 | Primary purpose                                                                    |
| :----------------------- | :--------------------------------------------------------------------------------- |
| Foundry Project Endpoint | Access Foundry project APIs, agents, models, and project capabilities              |
| Azure OpenAI Endpoint    | Access supported deployed models through OpenAI-compatible APIs                    |
| Tool-Specific Endpoint   | Access specialized AI services such as Speech, Language, and Document Intelligence |

#### **AI-103 Scenario-Based Revision**

| Exam scenario                                                   | Choose                      |
| :-------------------------------------------------------------- | :-------------------------- |
| Analyze customer feedback sentiment                             | Azure Language              |
| Identify named entities in text                                 | Azure Language              |
| Build a question-answering solution using language capabilities | Azure Language              |
| Convert audio recordings into text                              | Azure Speech                |
| Generate spoken responses from text                             | Azure Speech                |
| Translate English text into French                              | Azure Translator            |
| Extract invoice numbers and totals                              | Azure Document Intelligence |
| Process structured information from forms                       | Azure Document Intelligence |
| Extract information from video and audio                        | Azure Content Understanding |
| Analyze multiple types of content                               | Azure Content Understanding |

## Developer tools and SDKs

### Development Tools and Environments

Microsoft Foundry portal provides a graphical interface for managing AI resources, but developers also need tools to write, test, debug, and deploy application code.

Two common development environments are:

| Tool                         | Purpose                                       | Best suited for                                     |
| :--------------------------- | :-------------------------------------------- | :-------------------------------------------------- |
| Visual Studio                | Full Integrated Development Environment (IDE) | .NET and C# development                             |
| Visual Studio Code (VS Code) | Lightweight, extensible code editor           | Python, JavaScript, TypeScript, and other languages |

### Foundry Toolkit Extension for VS Code

Foundry Toolkit is a Visual Studio Code extension that simplifies Microsoft Foundry development.

It provides the following capabilities:

- Manage Foundry resources: Browse deployed models, agents, connections, and vector stores.
- Deploy AI models: Deploy models directly from the model catalog.
- Test models and agents: Use integrated playgrounds.
- Configure AI agents: Configure declarative and hosted agents using a visual designer and YAML files.
- Generate integration code: Generate code to connect agents to applications.

### Programming Languages Supported

Microsoft Foundry applications can be developed using several programming languages, including:

- Python
- C#
- JavaScript / Node.js
- TypeScript
- Java

Important: Microsoft Foundry is not restricted to Python or C#.

Developers can select languages and frameworks based on their application requirements.

### Three Important APIs and SDKs

This is the most important section for AI-103 revision.

| SDK / API             | Purpose                                                              | Example                                 |
| --------------------- | -------------------------------------------------------------------- | --------------------------------------- |
| Microsoft Foundry SDK | Connect to Foundry projects and access Foundry-specific assets       | Build AI agents                         |
| OpenAI API / SDK      | Interact with supported deployed models using OpenAI-compatible APIs | Build a GPT-powered chatbot             |
| Foundry Tools SDKs    | Access specialized Azure AI services                                 | Speech recognition, document processing |

#### **Microsoft Foundry SDK**

Used to programmatically interact with Foundry projects.

Provides access to Foundry-specific capabilities, including:

- AI agents
- Project assets
- Foundry IQ knowledge stores

Example: Build an AI agent that accesses organizational knowledge and uses tools to complete tasks.

Exam keyword: Foundry project integration and agent development → Microsoft Foundry SDK.

#### **OpenAI API / SDK**

Used to interact with Foundry models that support OpenAI-compatible API syntax.

Common applications include:

- AI chatbots
- Text generation
- Conversational AI applications

Important: The OpenAI SDK can work with compatible non-OpenAI models deployed in Foundry.

Exam keyword: Direct LLM interaction using OpenAI-compatible APIs → OpenAI SDK.

#### **Foundry Tools SDKs**

Used to integrate specialized AI capabilities into applications.

Examples:

- Azure Language
- Azure Speech
- Azure Translator
- Azure Document Intelligence
- Azure Content Understanding

These tools can also be accessed through REST APIs.

### AI-103 Scenario-Based Revision

| Exam scenario                                    | Correct tool          |
| ------------------------------------------------ | --------------------- |
| Develop a .NET-based AI application              | Visual Studio         |
| Develop a Python-based AI application            | VS Code               |
| Deploy Foundry models from VS Code               | Foundry Toolkit       |
| Test AI agents inside VS Code                    | Foundry Toolkit       |
| Configure agents using YAML                      | Foundry Toolkit       |
| Manage application source code                   | GitHub                |
| Get AI-powered coding suggestions                | GitHub Copilot        |
| Programmatically access Foundry agents           | Microsoft Foundry SDK |
| Build a chatbot using OpenAI-compatible APIs     | OpenAI SDK            |
| Integrate speech recognition into an application | Foundry Tools SDK     |

## Responsible AI

### What is Responsible AI?

Responsible AI means designing, developing, deploying, and using AI systems in ways that are fair, reliable, secure, transparent, and accountable.

AI systems often use probabilistic models, meaning their predictions are not always guaranteed to be correct.

This creates potential risks such as:

- Biased decisions
- Incorrect predictions
- Privacy violations
- Security vulnerabilities
- Discrimination
- Misuse of AI capabilities

Important: Developers must consider Responsible AI throughout the application development lifecycle, not just before deployment

### Six Principles of Responsible AI

This is the most important section for the exam.

| Principle            | Meaning                                                    | Example                                                                    |
| -------------------- | ---------------------------------------------------------- | -------------------------------------------------------------------------- |
| Fairness             | AI should treat everyone fairly without discrimination     | Loan approval system should not discriminate based on gender or ethnicity  |
| Reliability & Safety | AI should perform consistently and safely                  | Medical AI should be thoroughly tested to reduce incorrect recommendations |
| Privacy & Security   | AI must protect personal information and sensitive data    | Protect customer information used by AI applications                       |
| Inclusiveness        | AI should empower and benefit everyone                     | Design applications accessible to people with disabilities                 |
| Transparency         | Users should understand how AI works and its limitations   | Explain why an AI model made a prediction                                  |
| Accountability       | Humans and organizations remain responsible for AI systems | Developers and organizations take responsibility for AI decisions          |

### Understanding Each Principle

#### **Fairness**

Definition: AI systems should treat all individuals and groups fairly.

Key points:

- Avoid discrimination and bias.
- Use representative training datasets.
- Evaluate model performance across different population groups.
- Consider fairness throughout development.

Example: A bank's AI loan approval system should not unfairly favor applicants based on gender or ethnicity.

Exam keyword: Bias, discrimination, unequal treatment → Fairness.

#### **Reliability and Safety**

Definition: AI systems should operate reliably and safely under expected conditions.

Key points:

- Perform rigorous testing.
- Apply appropriate deployment management.
- Evaluate model confidence scores.
- Establish suitable confidence thresholds.
- Consider risks caused by incorrect predictions.

Example: An autonomous vehicle must make reliable decisions to reduce safety risks.

Exam keyword: Testing, prediction confidence, system failures → Reliability and Safety.

#### **Privacy and Security**

Definition: AI systems must protect sensitive information and respect user privacy.

Key points:

- Protect personal and confidential data.
- Secure training and inference data.
- Implement safeguards for customer content.
- Prevent unauthorized access.
- Consider privacy throughout the AI lifecycle.

Example: A healthcare AI application must protect patient information.

Exam keyword: Data protection, unauthorized access, sensitive information → Privacy and Security.

#### **Inclusiveness**

Definition: AI systems should be designed to benefit and empower everyone.

Key points:

- Consider people with different abilities and backgrounds.
- Make applications accessible.
- Include diverse perspectives during development.
- Test applications with diverse user groups.

Example: A voice-controlled AI application should accommodate users with different speech patterns and accessibility needs.

Exam keyword: Accessibility, diverse users, equal participation → Inclusiveness.

#### **Transparency**

Definition: Users should understand an AI system's purpose, behavior, and limitations.

Key points:

- Explain how the AI system works.
- Communicate model limitations.
- Explain factors affecting predictions.
- Provide relevant confidence information.
- Explain how personal data is collected, used, and retained.

Example: A loan approval system explains which factors influenced its prediction.

Exam keyword: Explainability, interpretability, limitations → Transparency.

#### **Accountability**

Definition: Humans and organizations must remain responsible for AI systems.

Key points:

- Establish governance frameworks.
- Define clear responsibilities.
- Ensure compliance with applicable standards.
- Maintain human oversight.
- Hold developers and organizations accountable for AI outcomes.

Example: An organization remains responsible for decisions made using its AI-powered recruitment system.

Exam keyword: Governance, responsibility, human oversight → Accountability.

### AI-103 Scenario-Based Revision

| Exam scenario                                                     | Responsible AI principle |
| ----------------------------------------------------------------- | ------------------------ |
| AI loan approvals discriminate against certain groups             | Fairness                 |
| Medical AI produces unsafe recommendations                        | Reliability and Safety   |
| AI exposes confidential customer information                      | Privacy and Security     |
| AI application cannot be used by people with disabilities         | Inclusiveness            |
| Users don't understand why AI made a decision                     | Transparency             |
| Organization must establish responsibility for AI decisions       | Accountability           |
| Model performance differs significantly across demographic groups | Fairness                 |
| AI predictions have low confidence and require validation         | Reliability and Safety   |
| Users need information about how their data is stored             | Transparency and Privacy |
| Developers must follow organizational AI governance policies      | Accountability           |

## Excersise

Steps:-

1.  In a web browser, open the Microsoft Foundry portal at https://ai.azure.com to start building

2.  If it is not already enabled, in the tool bar at the top of the page, enable the New Foundry option. Then, create a new project with a unique name; expanding the Advanced options area to specify the following settings for your project:
    - Foundry resource: Use the default name for your resource (usually {project_name}-resource)
    - Subscription: Your Azure subscription
    - Resource group: Create or select a resource group
    - Region: Select any of the AI Foundry recommended regions in this list

3.  Select create a wait for it to load below page

<img src="./images/foundry-page-1.png">

4.  On the Discover page, select the Models tab to view the Microsoft Foundry model catalog. Search for the gpt-5.2 model, and then select it in the search results to view its model card. Model cards provide information about models to help you understand their capabilities and limitations, and determine if they are suitable for your requirements.

<img src="./images/gpt5.2-details.png">

5.  Select Deploy with the default settings to create a deployment of the model. Model deployments enable you to work with a model in your project. When the model has been deployed, the model playground will open automatically to test

<img src="./images/ai-foundry-model-playground.png">

6.  In the Instructions box, enter the following instructions:

    <code>

         You are an AI assistant that can provide information and advice about AI software development.

    </code>

7.  In the chat window enter the query and see the response

    <code>

        Describe three key considerations for working with Large Language Models for AI application development.

    </code>

8.  Open Management Center

    Open Microsoft Foundry Portal.Click Manage in the top menu.View your Foundry resources and projects.

    Understand Resource vs. Project

    | Resource Level                              | Project Level                   |
    | ------------------------------------------- | ------------------------------- |
    | Parent Azure resource                       | Individual AI project           |
    | Manages shared services, models, and access | Manages project-specific assets |
    | Supports multiple projects                  | Belongs to one parent resource  |
    | Has a resource endpoint                     | Has a project endpoint          |

9. View Resource Endpoint:-

    Click Parent resource.Find the Resource Endpoint.
    This endpoint provides access to resource-level functionality, including shared Foundry Tools.

    View Project Endpoints:-

    Click Home to return to the project.
    Locate:
    - Key: Used for API key authentication.
    - Project Endpoint: Access models through the Responses API and Foundry-specific services, including agents.
    - Azure OpenAI Endpoint: Access supported models through OpenAI APIs, including Chat Completions and Responses.

    <img src="./images/ai-foundry-manage.png">

10. 