"""
LangExtract: A multi-language text analysis tool
Extracts and identifies languages from text content
"""

import re
from typing import Dict, List, Tuple
from langdetect import detect, detect_langs
import langcodes

class LangExtractor:
    def __init__(self):
        self.supported_languages = {
            'en': 'English',
            'zh-cn': 'Chinese (Simplified)',
            'ru': 'Russian',
            'ar': 'Arabic',
            'el': 'Greek',
            'ja': 'Japanese',
            'de': 'German'
        }

    def detect_language(self, text: str) -> str:
        """Detect the primary language of a text snippet"""
        try:
            lang_code = detect(text)
            return self.supported_languages.get(lang_code, lang_code)
        except Exception:
            return "Unknown"

    def detect_multiple_languages(self, text: str) -> List[Tuple[str, float]]:
        """Detect multiple languages with confidence scores"""
        try:
            langs = detect_langs(text)
            return [(self.supported_languages.get(lang.lang, lang.lang), lang.prob) for lang in langs]
        except Exception:
            return [("Unknown", 0.0)]

    def extract_language_sections(self, text: str) -> Dict[str, List[str]]:
        """Extract text sections by detected language"""
        # Split text into lines and sentences for better detection
        lines = text.strip().split('\n')
        sections = []

        for line in lines:
            # Split line into sentences if it contains multiple
            sentences = re.split(r'(?<=[.!?])\s+', line.strip())
            sections.extend(sentences)

        language_sections = {}

        for section in sections:
            section = section.strip()
            if section and len(section) > 5:  # Skip very short sections
                lang = self.detect_language(section)
                if lang not in language_sections:
                    language_sections[lang] = []
                language_sections[lang].append(section)

        return language_sections

    def analyze_text(self, text: str) -> Dict:
        """Comprehensive analysis of the text"""
        analysis = {
            'overall_languages': self.detect_multiple_languages(text),
            'language_sections': self.extract_language_sections(text),
            'sections': {}
        }

        # Analyze each section
        sections = re.split(r'Section \d+:', text)
        section_titles = re.findall(r'Section \d+: [^\n]+', text)

        for i, section_text in enumerate(sections[1:], 1):  # Skip empty first element
            if i <= len(section_titles):
                title = section_titles[i-1]
                # Remove the title from the content
                content = re.sub(r'^[^\n]*\n', '', section_text.strip())
                analysis['sections'][title] = {
                    'content': content,
                    'languages': self.detect_multiple_languages(content),
                    'language_sections': self.extract_language_sections(content)
                }

        return analysis

    def get_structured_analysis(self, text: str) -> Dict:
        """Get comprehensive structured analysis of text"""
        analysis = self.analyze_text(text)

        # Convert to more structured format
        structured = {
            "summary": {
                "total_sections": len(analysis['sections']),
                "detected_languages": len(analysis['language_sections']),
                "overall_languages": [
                    {
                        "language": lang,
                        "confidence": round(prob * 100, 2),
                        "confidence_percentage": f"{prob:.2%}"
                    } for lang, prob in analysis['overall_languages']
                ]
            },
            "sections": {},
            "language_breakdown": {}
        }

        # Structure sections
        for section_title, section_data in analysis['sections'].items():
            structured["sections"][section_title] = {
                "content_length": len(section_data['content']),
                "languages_detected": [
                    {
                        "language": lang,
                        "confidence": round(prob * 100, 2),
                        "confidence_percentage": f"{prob:.2%}"
                    } for lang, prob in section_data['languages']
                ],
                "language_segments": {
                    lang: len(texts) for lang, texts in section_data['language_sections'].items()
                }
            }

        # Structure language breakdown
        for lang, sections in analysis['language_sections'].items():
            structured["language_breakdown"][lang] = {
                "total_segments": len(sections),
                "segments": sections
            }

        return structured

    def format_analysis_as_json(self, text: str) -> str:
        """Return analysis as formatted JSON string"""
        import json
        structured = self.get_structured_analysis(text)
        return json.dumps(structured, indent=2, ensure_ascii=False)
def main():
    # Test text provided by user
    test_text = '''Section 1: Script Diversity
English: The quick brown fox jumps over the lazy dog.
Chinese (Simplified): 敏捷的棕色狐狸跳过了那条懒狗。
Russian: Быстрая коричневая лиса прыгает через ленивую собаку.
Arabic: الثعلب البني السريع يقفز فوق الكلب الكسول.
Greek: Η γρήγορη καφέ αλεπού πηδάει πάνω από τον τεμπέλικο σκύλο.

Section 2: Overlapping Identifiers
"In Berlin, they speak Deutsch, but the developer prefers Python. However, some prefer the Rust language for performance. $E = mc^2$ is universal."

Section 3: Edge Cases
Numerical/Symbolic: 12345 @#$% ^&*() _+ = 100%
Transliteration: Kon'nichiwa (Japanese Greeting) vs. こんにちは.
Code-Switching: "Ich habe a feeling that this script is working correctly."'''

    extractor = LangExtractor()

    print("=== LangExtract Structured Analysis ===\n")

    # Get structured analysis
    structured_analysis = extractor.get_structured_analysis(test_text)

    # Print summary
    print("SUMMARY:")
    print(f"Total sections analyzed: {structured_analysis['summary']['total_sections']}")
    print(f"Languages detected: {structured_analysis['summary']['detected_languages']}")
    print("\nOverall language distribution:")
    for lang_info in structured_analysis['summary']['overall_languages']:
        print(f"  {lang_info['language']}: {lang_info['confidence_percentage']}")

    # Print section details
    print("\nSECTION ANALYSIS:")
    for section_name, section_data in structured_analysis['sections'].items():
        print(f"\n{section_name}:")
        print(f"  Content length: {section_data['content_length']} characters")
        print(f"  Languages detected: {len(section_data['languages_detected'])}")
        for lang_info in section_data['languages_detected']:
            print(f"    {lang_info['language']}: {lang_info['confidence_percentage']}")
        print(f"  Language segments: {section_data['language_segments']}")

    # Print language breakdown
    print("\nLANGUAGE BREAKDOWN:")
    for lang, lang_data in structured_analysis['language_breakdown'].items():
        print(f"\n{lang} ({lang_data['total_segments']} segments):")
        for i, segment in enumerate(lang_data['segments'], 1):
            print(f"  {i}. {segment}")

    # Option to save as JSON
    print("\n" + "="*60)
    print("JSON OUTPUT (first 500 characters):")
    json_output = extractor.format_analysis_as_json(test_text)
    print(json_output[:500] + "..." if len(json_output) > 500 else json_output)

if __name__ == "__main__":
    main()