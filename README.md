# LangExtract

A Python tool for extracting and analyzing multiple languages from text content with structured output.

## Installation

1. Clone or download the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

   Or install manually:
   ```bash
   pip install langdetect langcodes
   ```

## Features

- **Multi-language Detection**: Identifies languages in text using advanced detection algorithms
- **Structured Output**: Returns clean, organized data in English
- **JSON Export**: Export analysis results as structured JSON
- **Section-based Analysis**: Breaks down text into sections and analyzes each part
- **Confidence Scoring**: Provides confidence scores for language detection

## Usage

### Import the tool:
```python
import langextract

# Create an extractor instance
extractor = langextract.LangExtractor()
```

### Get structured analysis:
```python
text = "Your multilingual text here..."
result = extractor.get_structured_analysis(text)

# Access structured data
print(f"Total languages: {result['summary']['detected_languages']}")
print(f"Sections analyzed: {result['summary']['total_sections']}")
```

### Export as JSON:
```python
json_output = extractor.format_analysis_as_json(text)
print(json_output)

# Or save to file
with open('analysis.json', 'w', encoding='utf-8') as f:
    f.write(json_output)
```

### Run examples:
```bash
# Human-readable structured output
python langextract.py

# JSON output only
python json_output.py

# Basic usage example
python example.py
```

## Output Structure

The structured output includes:

```json
{
  "summary": {
    "total_sections": 3,
    "detected_languages": 7,
    "overall_languages": [...]
  },
  "sections": {
    "Section Name": {
      "content_length": 271,
      "languages_detected": [...],
      "language_segments": {...}
    }
  },
  "language_breakdown": {
    "English": {
      "total_segments": 9,
      "segments": [...]
    }
  }
}
```

## Test Results

Successfully analyzes the provided multi-language test suite with:
- **7 languages detected**: English, Russian, Arabic, Greek, Japanese, etc.
- **3 sections processed**: Script Diversity, Overlapping Identifiers, Edge Cases
- **Structured breakdown**: Each language with its segments and confidence scores

## Test Results

When tested with the provided multi-language test suite, LangExtract successfully:

- Identified English as the dominant language overall
- Detected individual language sections including:
  - English sentences
  - Russian text
  - Arabic text
  - Greek text
  - Japanese text
- Handled mixed content and edge cases

## Limitations

- Language detection accuracy depends on text length and clarity
- Very short text snippets may be misclassified
- Mixed-language sentences may be assigned to the dominant language
- Requires sufficient training data for accurate detection

## Dependencies

- langdetect: For language detection
- langcodes: For language code handling

## Future Improvements

- Integration with more advanced language models (spaCy, fastText)
- Support for more languages
- Better handling of code-mixed text
- Confidence threshold filtering