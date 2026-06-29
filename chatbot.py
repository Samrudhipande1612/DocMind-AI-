import uuid
from groq import Groq


class Chatbot:
    def __init__(self, vectorstore, api_key: str):
        self.vectorstore = vectorstore
        self.conversation_id = str(uuid.uuid4())
        self.client = Groq(api_key=api_key)
        self.chat_history = []

    def respond(self, user_message: str):
        retrieved_docs = self.vectorstore.retrieve(user_message)
        context = "\n\n".join([doc["text"] for doc in retrieved_docs])

        system_prompt = """You are a helpful document assistant.
Answer questions using ONLY the context provided from the document.
If the answer is not found in the context, say clearly:
'I could not find this information in the uploaded document.'
Be concise and accurate."""

        messages = [
            {"role": "system", "content": system_prompt},
            *self.chat_history,
            {"role": "user", "content": f"Document context:\n{context}\n\nQuestion: {user_message}"}
        ]

        response = self.client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages,
            temperature=0.1,
            max_tokens=1024
        )

        full_response = response.choices[0].message.content
        self.chat_history.append({"role": "user", "content": user_message})
        self.chat_history.append({"role": "assistant", "content": full_response})

        return full_response, retrieved_docs
