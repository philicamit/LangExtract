#!/usr/bin/env python3
"""
Example usage of LangExtract tool
"""

import langextract

def main():
    # Create an extractor instance
    extractor = langextract.LangExtractor()

    # Example text with multiple languages
    sample_text = """
    Hello! This is English text.
    Bonjour! Ceci est du texte français.
    ¡Hola! Este es texto en español.
    """

    print("=== LangExtract Usage Example ===\n")

    # Basic language detection
    print("Sample text analysis:")
    languages = extractor.detect_multiple_languages(sample_text)
    for lang, confidence in languages:
        print(f"  {lang}: {confidence:.1%}")

    # Full analysis
    print("\nFull analysis:")
    analysis = extractor.analyze_text(sample_text)

    print("Language sections found:")
    for lang, sections in analysis['language_sections'].items():
        print(f"  {lang}: {len(sections)} segments")

    # Test with your original text
    print("\n" + "="*50)
    print("Testing with your multi-language text...")

    test_text = """Section 1: Script Diversity
English: The quick brown fox jumps over the lazy dog.
Chinese (Simplified): 敏捷的棕色狐狸跳过了那条懒狗。
Russian: Быстрая коричневая лиса прыгает через ленивую собаку."""

    analysis = extractor.analyze_text(test_text)

    print("Detected languages in test text:")
    for lang, prob in analysis['overall_languages']:
        print(f"  {lang}: {prob:.1%}")

if __name__ == "__main__":
    main()