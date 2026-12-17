# LinkedIN AI Agent

## Overview

A lightweight AI-Powered application that convert content collected in Notion into LinkedIn posts

## Workflow

Notion -> AI Generation -> Human Approval -> LinkedIN

## Teachnology Stack

- Python 3.12
- Notion API 
- VS code
- Git
- AI Provider (to be decided)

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