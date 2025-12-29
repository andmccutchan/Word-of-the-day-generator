import requests
from bs4 import BeautifulSoup
import json

def get_word_of_the_day():
    """
    Scrapes Merriam-Webster's Word of the Day
    """
    url = "https://www.merriam-webster.com/word-of-the-day"
    
    try:
        # Fetch the page
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        
        # Parse HTML
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Extract word
        word_element = soup.find('h2')
        word = word_element.text.strip() if word_element else "N/A"
        
        # Extract definition
        definition_element = soup.find('div', class_='wod-definition-container')
        if definition_element:
            definition_text = definition_element.find('p')
            definition = definition_text.text.strip() if definition_text else "N/A"
        else:
            definition = "N/A"
        
        # Extract "Did You Know" section
        did_you_know_section = soup.find('div', class_='did-you-know-box')
        did_you_know = ""
        if did_you_know_section:
            paragraphs = did_you_know_section.find_all('p')
            did_you_know = ' '.join([p.text.strip() for p in paragraphs])
        
        return {
            'word': word,
            'definition': definition,
            'did_you_know': did_you_know,
            'url': url
        }
        
    except requests.exceptions.RequestException as e:
        print(f"Error fetching word of the day: {e}")
        return None

def display_word(word_data):
    """
    Displays the word of the day in a formatted way
    """
    if not word_data:
        print("Could not retrieve word of the day")
        return
    
    print("=" * 60)
    print(f"MERRIAM-WEBSTER WORD OF THE DAY")
    print("=" * 60)
    print(f"\nWord: {word_data['word'].upper()}")
    print(f"\nDefinition:\n{word_data['definition']}")
    
    if word_data['did_you_know']:
        print(f"\nDid You Know?\n{word_data['did_you_know']}")
    
    print(f"\nRead more at: {word_data['url']}")
    print("=" * 60)

if __name__ == "__main__":
    # Get and display the word of the day
    word_data = get_word_of_the_day()
    display_word(word_data)
    
    # Optionally save to JSON file
    if word_data:
        with open('word_of_the_day.json', 'w') as f:
            json.dump(word_data, f, indent=2)
        print("\nSaved to word_of_the_day.json")