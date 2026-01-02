# Feeda AI Hub Live – Intent-Based Search API

Feeda AI Hub Live is a FastAPI-powered intent-based discovery API that allows users to search **Apps, GPTs, and Agents** listed on **Feeda.com** using simple natural language queries such as:

- travel agents
- music apps
- crypto gpts

The API automatically detects **category intent** and **resource type**, fetches live data from Feeda APIs, and returns clean, UI-ready JSON responses.

---

## WHAT THIS API DOES

- Accepts natural language search queries
- Detects category intent (travel, music, crypto, etc.)
- Detects type intent (apps, gpts, agents)
- Fetches live data from Feeda WordPress APIs
- Filters results by exact category match
- Returns structured, frontend-friendly responses
- Provides a health endpoint for monitoring

---

## SUPPORTED RESOURCE TYPES

- apps
- gpts
- agents

---

## SUPPORTED CATEGORIES

food  
music  
fashion  
travel  
real estate  
sports  
crypto  
health  
fitness  
education  
entertainment  
shopping  
utilities  

---

## INTENT-BASED QUERY FORMAT

Users must provide queries in the following format:


### Valid Examples
travel agents
music apps
crypto gpts
health agents


### Invalid Examples
show me travel tools
best ai for music


(Invalid formats return a helpful usage message.)

---

## HOW THE SYSTEM WORKS

1. User sends a query string
2. Query is converted to lowercase and split into words
3. Category is extracted from predefined categories
4. Type is extracted from predefined types
5. Corresponding Feeda API endpoint is called
6. Results are filtered by exact category match
7. Clean JSON response is returned

---

## API ENDPOINTS

### SEARCH

**GET** `/search`

#### Query Parameters

| Name  | Type   | Required | Description |
|-----|--------|----------|-------------|
| query | string | yes | Natural language query (e.g. `travel agents`) |

#### Example Request
/search?query=travel agents


#### Example Response
```json
{
  "agents": [
    {
      "title": "AI Travel Planner",
      "short_text": "Autonomous travel planning agent",
      "image": "https://feeda.com/image.jpg",
      "category": ["Travel"],
      "site_url": ""
    }
  ]
}
HEALTH CHECK

GET /health

Used for uptime and deployment checks.

Example Response
{
  "status": "ok"
}

FEEDA DATA SOURCES

The API fetches live data from the following Feeda endpoints:

Agents
https://feeda.com/wp-json/getfeedaagents/v1/get-feeda-agents

Apps
https://feeda.com/wp-json/getfeedaapps/v1/get-feeda-apps

GPTs
https://feeda.com/wp-json/getfeedagpts/v1/get-feeda-gpts

(Note: GPT endpoint requires a secret key.)

##FILTERING LOGIC

Only items that explicitly belong to the requested category are returned.

if category not in item_categories:
    continue


This ensures high-quality and accurate results.

RESPONSE SCHEMA

Each returned item follows this structure:

{
  "title": "Item title",
  "short_text": "Short description",
  "image": "Image URL",
  "category": ["Category"],
  "site_url": "External link"
}

This format is optimized for:

Cards

Lists

Search results

Marketplaces

ERROR HANDLING

If category or type intent is missing:

{
  "message": "Please use format like: 'travel agents', 'music apps', 'crypto gpts'"
}


#If Feeda APIs fail, an empty result set is safely returned.

TECH STACK
Python 3.9+
FastAPI
Requests
REST APIs

Rule-based intent detection

#RUNNING LOCALLY
Install Dependencies
pip install fastapi uvicorn requests

Start Server
uvicorn main:app --reload

API Docs
http://localhost:8000/docs

USE CASES

AI discovery platforms

SaaS directories

LLM-powered assistants

AI marketplaces

Search and recommendation systems

LICENSE

For educational and internal platform use.


###All data belongs to Feeda.com.