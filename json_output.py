#!/usr/bin/env python3
"""
LangExtract JSON Output Example
Demonstrates how to get structured JSON output from the LangExtract tool
"""

import langextract
import json

def main():
    # Your test text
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

    # Create extractor
    extractor = langextract.LangExtractor()

    # Get structured analysis
    structured_data = extractor.get_structured_analysis(test_text)

    # Output as formatted JSON
    print("=== Structured JSON Output ===")
    print(json.dumps(structured_data, indent=2, ensure_ascii=False))

    # Save to file (optional)
    with open('langextract_output.json', 'w', encoding='utf-8') as f:
        json.dump(structured_data, f, indent=2, ensure_ascii=False)

    print("\n=== Summary ===")
    print(f"Total sections: {structured_data['summary']['total_sections']}")
    print(f"Languages detected: {structured_data['summary']['detected_languages']}")
    print(f"Output saved to: langextract_output.json")

if __name__ == "__main__":
    main()