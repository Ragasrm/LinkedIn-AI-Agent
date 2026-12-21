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
| AI Provider | To be decided |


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
AI-content-Generation (Pending)
    |
    v
Image Generation (pending)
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

### services/notion_service.py

- Manage communication with the Notion API.

| Function | Responsibilities |
|---|---|
| fetch_all_blocks | Retrive blocks using pagination |
| fetch_nested_blocks | Recursively fetch and normalize the blocks |

### parsers/notion_block_parser.py

- Responsible for Parsing and normalizing raw notion block data.

| Function | Responsibilities |
|---|---|
| parse_rich_text | Extract text and embbed URL from a Notion rich text block. |
| parse_block | Normalize an individual block |

### processors/topic_processor.py

- Responsible for Parsing and normalizing raw notion block data.

| Function | Responsibilities |
|---|---|
| parse_rich_text | Extract text and embbed URL from a Notion rich text block. |
| parse_block | Normalize an individual block |
| parse_rich_text | Extract text and embbed URL from a Notion rich text block. |
| parse_block | Normalize an individual block |



## Environment setup

### 1. create a virtual environment

A virtual env isolates project dependencies and prevent conflicts with system python.

```bash
python3.12 -m venv .venv
```

### 2.Activate the venv

```bash
source .venv/bin/activate
```

### 3. install dependencies
```bash
python -m pip install -r requirements.txt                 
```

### 4. Configure env variable
```bash
cp .env.example .env               
```

Configure the following variable in `.env`:

- NOTION_API_KEY=
- NOTION_PAGE_ID=


### 5.Run the application
```bash
python main.py             
```

## Security

- Never commit API credentials
- Store sensitive configuration in `.env`
- Exclude generated file using `.gitignore`

## Developmemnt Roadmap

- [X] Project initialization
- [X] Virtual environment setup
- [X] Dependency management
- [X] Notion API integration
- [X] Retrive Notion JSON Response
- [ ] Extract and structure notion content
- [ ] AI content generation
- [ ] Image Generation
- [ ] Human Review and Approval
- [ ] LinkedIn Publishing


## Development Cost

Target MVP budget: ₹0.

## Project Status

Phase 1: Notion API integration completed