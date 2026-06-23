import difflib
import os
import openai

class ChatbotEngine:
    def __init__(self, roadmap_data):
        """
        Initialize the engine with the full roadmap data.
        roadmap_data: dict containing all roadmaps (e.g., {'python': {...}, 'javascript': {...}})
        """
        self.roadmap_data = roadmap_data
        self.api_key = os.getenv('OPENAI_API_KEY')
        if self.api_key:
            self.client = openai.OpenAI(api_key=self.api_key)
        else:
            self.client = None

    def get_response(self, message, context_language=None, system_context=None):
        """
        Generate a response based on the message and the current context (language).
        system_context: Optional string (e.g., extracted text from an image) to prepend to information.
        """
        message_clean = message.lower().strip()
        
        # Motivational triggers
        completion_keywords = ['completed', 'done', 'finished']
        is_completion = any(kw in message_clean for kw in completion_keywords)
        
        if is_completion:
            import random
            motivations = [
                "Great job! Keep pushing forward!",
                "Amazing progress! You're doing great!",
                "Another step closer to mastery!",
                "Level up! Keep the momentum going!",
                "Fantastic! Your hard work is paying off!",
                "Excellent! On to the next challenge!",
                "You're on fire! Stay focused and keep learning!",
                "Brilliant! You've got this!",
                "One more topic down, many more skills gained!",
                "Success is built one step at a time. well done!"
            ]
            return random.choice(motivations)

        # If API key is present, use OpenAI
        if self.client:
            return self._query_openai(message, context_language, system_context)
        
        # Fallback to local logic
        return self._query_local(message, context_language)

    def _query_openai(self, message, context_language, system_context=None):
        try:
            # Construct system prompt based on context
            system_prompt = "You are an expert AI Tutor helping a student learn programming. "
            
            if system_context:
                system_prompt += f"The user is asking about the following code/text extracted from an image:\n\n{system_context}\n\n"

            if context_language and context_language in self.roadmap_data:
                roadmap = self.roadmap_data[context_language]
                system_prompt += f"The student is currently studying the '{roadmap['title']}' roadmap. "
                system_prompt += "Here is the curriculum structure:\n"
                for step in roadmap.get('steps', []):
                    system_prompt += f"- {step['title']}: {step['description']}\n"
                system_prompt += "Use this curriculum to answer their questions. If they ask about a specific step, refer to it details. "
            else:
                system_prompt += "The student hasn't selected a specific roadmap yet. Guide them generally. "

            system_prompt += "Keep answers concise, encouraging, and helpful. Use **bold** for key terms."

            response = self.client.chat.completions.create(
                model="gpt-4o-mini", # or gpt-3.5-turbo
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": message}
                ],
                max_tokens=300
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"OpenAI Error: {e}")
            return "I'm having trouble connecting to my brain! Falling back to local mode... " + self._query_local(message, context_language)

    def _query_local(self, message, context_language):
        """
        Local fallback logic using simple matching.
        """
        message = message.lower()
        
        # 1. basic greetings
        if any(word in message for word in ['hello', 'hi', 'hey']):
            return "Hello! I'm your AI Tutor. Ask me anything about the roadmap steps!"

        # 2. Check if we have a valid context (e.g., user is looking at 'python' roadmap)
        if context_language and context_language in self.roadmap_data:
            return self._query_roadmap_local(message, self.roadmap_data[context_language])
        
        # 3. Fallback if no specific context
        return "I'm not sure which roadmap you are asking about. Try asking 'Tell me about Python' or 'What is React?'"

    def _query_roadmap_local(self, message, roadmap_content):
        """
        Search within a specific roadmap's steps for relevant keywords.
        """
        steps = roadmap_content.get('steps', [])
        
        # 1. Try to find a specific step mention (e.g., "step 1", "step 2")
        for step in steps:
            if step['title'].split('.')[0].lower() in message: # matches "1", "2" etc if title is "1. Basics"
                 return f"**{step['title']}**: {step['description']}"

        # 2. Keyword search in titles and descriptions
        best_match = None
        highest_score = 0.0

        for step in steps:
            content_text = f"{step['title']} {step['description']}".lower()
            message_words = set(message.split())
            content_words = set(content_text.split())
            overlap = len(message_words.intersection(content_words))
            
            if overlap > highest_score:
                highest_score = overlap
                best_match = step
        
        if highest_score > 0:
            return f"I found something relevant in **{best_match['title']}**: {best_match['description']}"

        return f"That's a good question about {roadmap_content['title']}. I recommend following the steps in order: " + \
               ", ".join([s['title'] for s in steps[:3]]) + "..."
