# LinkedIN AI Agent

## Overview

A lightweight AI-Powered application designed to convert research content collected in Notion into Professional LinkedIn posts

The project follows an incremental, cost-effective development apprach using python and external APIs.

## Project Objectivre
 - Retrieve research content from Notion.
 - Identify and select indivitual topics
 - Generate LinkedIn POST usinh AI
 - Generate relevan images.
 - Review and approve generated content
 - Publish approved content on linkedIn

## Teachnology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Application development |
| Notion API | Content retrieval |
| notion-client | Notion API communication |
| python-dotenv | Environment configuration |
| VS Code | Development environment |
| Git | Version control |
| Groq API | AI-powered content generation |
| GPT-0SS 120B | Model - Teachnical analysis and LinkedIn post generation |
| groq | Official Python Groq SDK |
| JSON Schema | Structured AI response enforcement |
| Cloudflare Workers AI | AI-powered image generation |
| Leonardo Lucid Origin | Model - Image generation (`@cf/leonardo/lucid-origin`) |
| requests | HTTP communication with Cloudflare Workers AI |


## Application Architechture
```text
Notion API
    |
    v
Notion Service
    |
    v
Block Parser
    |
    v
Normalized Notion JSON
    |
    v
Topic processor
    |
    v
Manual topic selection
    |
    v
AI-Ready JSON Payload
    |
    v
LinkedIn Prompt builder
    |
    v 
Groq AI service (GPT-0SS 120B)
    |
    v 
Structured JSON Response
    |
    v  
Response Parsing & validation
    |
    v
LinkedIn POST Generation
    |
    v
Image Generation - Cloudflare Workers AI (in progress)
    |
    v
Human Approval (pending)
    |
    v
Linkedin Publishing (pending)

```

## Module Responsibilites


### main.py
Application entry point responsible for:

- Load environment variables from the .env file.
- Initialize the Notion API client with the provided API key and page ID.
- Retrieve and process data from the Normalized Notion content.
- Identify and select the indivial topics
- Prepare the selected topic for AI content generation

### parsers/notion_block_parser.py

- Responsible for Parsing and normalizing raw notion block data.

| Function | Responsibilities |
|---|---|
| parse_rich_text() | Extract text and embbed URL from a Notion rich text block. |
| parse_block() | Normalize an individual block |

### processors/topic_processor.py

- Responsible for topic selection and AI payload preparation

| Function | Responsibilities |
|---|---|
| extract_topic() | Identify direct child page as individual topic |
| select_topic() | Display available topics and Validate manual selection |
| extract_content() | Recurvively combine text content and extract unique URLS |
| optimize_blocks | Optimize normalized blocks while preserving hierarchy, URLs and metadata |
| prepare_ai_payload | Construct the final AI-ready JSON Payload |

### prompts/linkedin_promp.py
Responsible for defining expected structure of AI-generated LinkedIn Content

| Function | Responsibilities |
|---|---|
| LINKEDIN_POST_SCHEMA | Define expected JSON structure for AI-generated linkedin content |


### schemas/Linkedin_promp.py
Responsible for constructing reusable LinkedIn content
generation instructions.

| Function | Responsibilities |
|---|---|
| build_linkedIn_prompt() | Build a linkedin content generation prompt using the selected Notion topics |


### services/notion_service.py

- Manage communication with the Notion API.

| Function | Responsibilities |
|---|---|
| fetch_all_blocks() | Retrive blocks using pagination |
| fetch_nested_blocks() | Recursively fetch and normalize the blocks |

### services/ai_service.py
- Responsible for communication with the Groq AI API, 
- LinkedIN content generation and Response validation

| Function | Responsibilities |
|---|---|
| create_client() | Create a client for the Groq API Clinet |
| generate_text() | Send a prompt to a GPT model and return its generated text |
| generate_linkedIn_post() | Generate linkedIn content from optimized Notion research data. |
| parse_linkedin_response() | Parse and Validate AI-generated LinkedIn content |

### services/image_service.py
- Responsible for image generation using Cloudflare Workers AI.
- Independent of Notion retrieval, LinkedIn content generation and publishing.

| Function | Responsibilities |
|---|---|
| generate_image() | Validate configuration, send the image generation request, decode the Base64 response and return image bytes |



## Pre-requisites

- Internet connection
- Python 3.12
- VS code
- Notion account
- Notion API integration 
- Notion API token
- Notion Parent Page ID



## Environment setup

### 1. create a virtual environment

A virtual env isolates project dependencies and prevent conflicts with system python.

```bash
python3.12 -m venv .venv
```

### 2.Activate the venv

macOS / Linux:

```bash
source .venv/bin/activate
```

Windows Powershell:

```?```

### 3. install dependencies
```bash
python -m pip install -r requirements.txt                 
```

### 4. Configure env variable

For new setup, copy the configuration template if the .env
file does not already exist.

```bash
cp .env.example .env               
```

Configure the following variable in `.env`:

- NOTION_API_KEY=your_api_key
- NOTION_PAGE_ID=your_page_id

```dotenv
AI_PROVIDER=groq
API_KEY=api_key
MODEL=openai/gpt-oss-120b
```

create an API key using Groq console
https://console.groq.com/keys

Image generation configuration:

```dotenv
IMAGE_PROVIDER=cloudflare
CLOUDFLARE_ACCOUNT_ID=your_account_id
CLOUDFLARE_API_TOKEN=your_api_token
IMAGE_MODEL=@cf/leonardo/lucid-origin
```

create an API token with Workers AI permission using Cloudflare dashboard
https://dash.cloudflare.com/profile/api-tokens

Test image generation independently:

```bash
python test_image_service.py
```

The generated image is saved to `output/image/`.


### 5.Run the application

```bash
python main.py             
```
Example terminal output:

```text
Retrieving Notion Content...

Available Topic
------------------------------------------------------
1. Agentic AI
2. Modal context protocol
3. RAG Architecture
0. Exit

Select a topic: 1
```

The application display an optimized JSON payload for the selected topic:

## Example AI-Ready Payload
```json
{
    "title": "Agentic AI",
    "blocks":[
        {
            "type":"heading_1", 
            "content": "Introduction"
        },
        {
            "type":"paragraph", 
            "content": "AI agent can use tools"
            "urls":[
                "https://example.com/ai"
            ]
        },
        {
            "type":"code", 
            "content": "print('Hellow AI')"
            "metadata":{
                language: "python"
            }
        }
    ]
}
```

The opitimized payload preservers meaningfull content, embbeded hyperlinks, block types, technical metadata and nested content hierarchy.

## Exception Handling

The application handle centralized exception handling at the application entry point.

Supported failur handling includes:

- Missing environment configuration
- Notion API failure
- API reuqtest timeouts
- Invalid values
- User interruption
- Unexpected application exceptions.

## Security

- Never commit API credentials
- Store sensitive configuration in `.env`
- Exclude generated file using `.gitignore`

## Developmemnt Roadmap

### Phase 1 - Project Setup and Notion Integration

- [X] Project initialization
- [X] Python And Virtual environment setup
- [X] Dependency management
- [X] Notion API integration
- [X] Retrive Notion JSON Response
- [X] Project Documentation

### Phase 2 - Notion Content Extraction and Processing

- [X] Notion block structure analysis
- [X] Common block parsing
- [X] Rich text and hyperlink extraction
- [X] Special block type handling
- [X] Multiple block parsing
- [X] Recursive block retrieval
- [X] Child page retrieval
- [X] Pagination
- [X] Pagination and recursion integration
- [X] Topic Extraction
- [X] Manual topic selection
- [X] Selected topic JSON verification
- [X] AI payload optimization
- [X] Centralized exception handling
- [X] Architecture review
- [X] Manual functional validation
- [X] Documentation

### Phase 3 - AI content Geneation

- [X] AI provider and model selection
- [X] AI Environment configuration
- [X] GROQ SDK installation
- [X] AI service implementation and connectivity testing
- [X] AI input and output strcuture definition
- [X] LinkedIN prompt template deinition
- [X] LinkedIn content generation from LLM
- [X] JSON schema definition
- [X] Structured Output enforcement
- [X] Response parsing and validation
- [X] Integration with main.py
- [X] Functional testing and clean up
- [X] Update README file for Documentation

### AI Response Structure

```json
{
        "title": "Generated POST Tile",
        "technical_analysis": {
                "summary": "Techiical overview",
                "key_insights": [],
                "practical_use_cases": [],
                "limitations": [],
        },
        "post_content": "Generated LinkedIn post",
        "hashtags":[],
        "source_urls": [],
        "research_limitations": [],
    }
```

### Phase 4 - Image Generation

- [X] Evaluate and select Image generation provider
- [X] Configure image generation provider env variable
- [X] Install required dependency 
- [X] Implement and test basic image generation service
- [ ] Define vistual story input and output strcuture
- [ ] Generate re usable vistual story
- [ ] Generate IMage form vistual story
- [ ] Image validation and local storage
- [ ] Integrate image generation with main.py
- [ ] Functional testing and cleanup
- [ ] Update README documentation


## Development Cost

Target MVP budget: ₹0.

Target: Use free and open-source technologies whereever possible, subject to API usage limit

## Project Status

Phase 1: Project Setup and Notion Integration

Phase 2: Notion Content Extraction and Processing

Phase 3: AI content Geneation

Phase 4: Image Generation -> In progress

Current Milestone: Image Generation - Basic Cloudflare Workers AI image generation service implemented and tested.

Next Milestone: Define visual story input and output structure.