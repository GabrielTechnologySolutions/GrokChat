from grok import GrokClient
import os

class GrokChatClient:
    def __init__(self, api_key):
        self.client = GrokClient(api_key)
    
    def get_response(self, input_text):
        response = self.client.query(input_text)
        return response