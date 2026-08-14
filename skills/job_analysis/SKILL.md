@'
---
name: job-analysis
description: Convert a job description from text or a job URL into structured job information and JSON.
---

# Job Analysis Skill

## Purpose

Convert a job description from text or a job URL into structured job information.

The skill uses the existing JobPilot scraper, analyzer, and Pydantic models to produce structured JSON.

## Input

The skill accepts:

- Job description text
- Job posting URL

If a job URL is provided, the URL must be processed by `scrape_job_url()` before analysis.

## Workflow

1. Accept a job description or job URL.
2. If the input is a URL, call `scrape_job_url(url)`.
3. Extract readable text from the webpage.
4. Pass the extracted text to `analyze_jd()`.
5. Use the `JobDescription` schema for structured output.
6. Convert the result using `model_dump()`.
7. Return the structured job information as JSON.

## Web Scraping

The scraper:

1. Sends an HTTP GET request using `requests`.
2. Uses a browser-like User-Agent.
3. Applies a request timeout.
4. Raises an error when the request fails.
5. Parses HTML using BeautifulSoup.
6. Removes `script`, `style`, `nav`, `footer`, and `header` elements.
7. Extracts readable text from the page.
8. Returns the extracted text.

## Job Analysis

The analyzer uses the configured language model with structured output based on the `JobDescription` schema.

The analyzer must:

- Use only information explicitly present in the job description.
- Never invent or assume information.
- Return `null` for unavailable single-value fields.
- Return empty lists for unavailable list fields.
- Group technical skills into the appropriate categories.
- Keep responsibilities and qualifications separate.
- Extract minimum and maximum experience when available.
- Keep skill names short and clear.
- Follow the `JobDescription` schema exactly.

## Output Schema

The structured result contains:

### Basic Information

- `job_title`
- `company`
- `location`
- `job_type`
- `seniority`
- `salary`

### Experience

- `minimum_years`
- `maximum_years`

### Skills

- `programming`
- `frameworks`
- `ai_ml`
- `databases`
- `cloud`
- `tools`
- `other`

### Job Details

- `responsibilities`
- `qualifications`

## Output

The final structured result is converted into JSON using:

`result.model_dump()`

The JSON is displayed in the Streamlit application.

## Components

### app.py

Handles the Streamlit interface, input selection, workflow execution, result display, and error handling.

### scraper.py

Converts a job URL into readable webpage text.

### analyzer.py

Analyzes the job description using the language model and returns a `JobDescription` object.

### models.py

Defines the Pydantic schemas used for structured job information.

## Error Handling

- Validate that the user provides either job description text or a URL.
- Handle HTTP and scraping errors.
- Handle analysis errors.
- Do not invent missing information.
- Display meaningful error messages to the user.
'@ | Set-Content -Path ".\skills\job_analysis\SKILL.md" -Encoding UTF8