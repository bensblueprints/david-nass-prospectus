#!/usr/bin/env python3
"""
Translate David Nass prospectus from German to English
"""

from openai import OpenAI
import os

client = OpenAI()

# Read the German text
with open('/home/ubuntu/upload/prospectus.txt', 'r', encoding='utf-8') as f:
    german_text = f.read()

# Split into manageable chunks (by sections/paragraphs)
# We'll split by page numbers and major sections
chunks = []
current_chunk = []
lines = german_text.split('\n')

chunk_size = 100  # lines per chunk
for i in range(0, len(lines), chunk_size):
    chunk = '\n'.join(lines[i:i+chunk_size])
    if chunk.strip():
        chunks.append(chunk)

print(f"Total chunks to translate: {len(chunks)}")

# Translate each chunk
translated_chunks = []
for i, chunk in enumerate(chunks):
    print(f"Translating chunk {i+1}/{len(chunks)}...")
    
    try:
        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[
                {"role": "system", "content": "You are a professional translator specializing in financial and investment documents. Translate the following German text to English. Maintain professional tone, financial terminology accuracy, and document structure. Keep formatting markers like page numbers intact. Translate 'David Nass' name correctly."},
                {"role": "user", "content": f"Translate this German text to English:\n\n{chunk}"}
            ],
            temperature=0.3
        )
        
        translated = response.choices[0].message.content
        translated_chunks.append(translated)
        
    except Exception as e:
        print(f"Error translating chunk {i+1}: {e}")
        translated_chunks.append(chunk)  # Keep original if translation fails

# Combine all translated chunks
full_translation = '\n\n'.join(translated_chunks)

# Save the translated content
with open('/home/ubuntu/david_nash_prospectus/prospectus_english.txt', 'w', encoding='utf-8') as f:
    f.write(full_translation)

print("\nTranslation complete!")
print(f"Output saved to: /home/ubuntu/david_nash_prospectus/prospectus_english.txt")
