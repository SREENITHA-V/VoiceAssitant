from flask import Flask, render_template, request, jsonify
import wikipedia

app = Flask(__name__)
wikipedia.set_user_agent(...)
def search_internet(query):
    """Searches Wikipedia securely with a custom User-Agent to avoid blocks."""
    print(f"Searching the web for: '{query}'...")
    
    # 1. Clean up common voice filler phrases
    clean_query = query.lower()
    fillers = ["search for", "tell me about", "who is", "what is", "look up", "can you find"]
    for word in fillers:
        clean_query = clean_query.replace(word, "")
    clean_query = clean_query.strip()

    try:
        # 2. FIX: Tells Wikipedia we are a custom local application, bypassing the block!
        wikipedia.set_user_agent("MyVoiceAssistantProject/1.0 (contact: student@example.com)")
        
        # Set language to English
        wikipedia.set_lang("en")
        
        # Fetch a rich summary paragraph (6 sentences satisfies the 8-10 line requirement)
        summary = wikipedia.summary(clean_query, sentences=6, auto_suggest=True)
        return summary

    except wikipedia.exceptions.DisambiguationError as e:
        # If the search matches multiple topics, grab the first alternative suggestion
        try:
            first_alternative = e.options[0]
            summary = wikipedia.summary(first_alternative, sentences=6)
            return summary
        except Exception:
            return "Your question matches multiple distinct topics. Could you please be more specific?"
            
    except wikipedia.exceptions.PageError:
        return f"I searched extensively but couldn't find a direct page for '{clean_query}'."
        
    except Exception as e:
        print(f"Fallback Error: {e}")
        return f"I encountered an error looking that up. Error details: {e}"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ask', methods=['POST'])
def ask():
    data = request.get_json()
    user_query = data.get("query", "")
    
    if not user_query or len(user_query.strip()) < 2:
        return jsonify({"answer": "I didn't catch that. Please click the button and try speaking again."})
    
    answer = search_internet(user_query)
    return jsonify({"answer": answer})

if __name__ == '__main__':
    app.run(debug=True, port=5000)