from flask import Flask, request, jsonify
from flask_cors import CORS
from openai import OpenAI  # <-- This is the new, modern way to import it!

app = Flask(__name__)
CORS(app) 

# --- SET UP OPENAI CLIENT HERE ---
# Replace the text below with your actual API key that starts with sk-
client = OpenAI(api_key="YOUR_OPENAI_API_KEY_HERE")

@app.route('/generate-insight', methods=['POST'])
def generate_insight():
    # 1. Receive data from Tableau
    data_from_tableau = request.json.get('data')
    print(">>> SUCCESS! Data received from Tableau: ", data_from_tableau)

    # 2. Build the prompt
    prompt = f"""
    You are an expert Data Analyst summarizing data for a busy Director.
    I will provide you with raw data from a Tableau sales chart. 
    Give me insights the director can draw from the data as bullets.
    It is important to include growth percentages, YOY, MOM etc if possible and make the insights more measurable.
    
    Here is the data:
    {data_from_tableau}
    """

    try:
        # 3. New modern syntax to talk to ChatGPT
        response = client.chat.completions.create(
            model="gpt-3.5-turbo", 
            messages=[{"role": "user", "content": prompt}],
            max_tokens=100
        )
        
        # 4. Extract the text and send it back to Tableau
        insight = response.choices[0].message.content.strip()
        print(">>> AI INSIGHT GENERATED: ", insight)
        return jsonify({"insight": insight})
        
    except Exception as e:
        # THIS PRINTS THE EXACT ERROR TO YOUR VS CODE TERMINAL
        print(">>> OPENAI ERROR: ", e)
        return jsonify({"insight": "Error connecting to AI. Please try again."}), 500

if __name__ == '__main__':
    app.run(port=5000, debug=True)