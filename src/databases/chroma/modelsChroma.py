# modelsChroma.py
import asyncio
from langchain.schema import Document
from langchain_openai import OpenAIEmbeddings
from langchain_community.embeddings.sentence_transformer import SentenceTransformerEmbeddings
# Add this at the top of your file (after imports)
import logging

logger = logging.getLogger("crudChroma")
logger.setLevel(logging.INFO)
handler = logging.StreamHandler()
formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
handler.setFormatter(formatter)
if not logger.hasHandlers():
    logger.addHandler(handler)

# embedding model options
async def generate_embedding(text, option = "openai"):
    logger.info(f"Generating embdeegins for {text}")
    if option == "openai":
        embedding_model = OpenAIEmbeddings(model="text-embedding-ada-002")
    else:
        embedding_model = SentenceTransformerEmbeddings(model="all-MiniLM-L6-v2")
    
    return embedding_model.embed_query(text)

'''
1. Consider using text-embedding-3-large as an embedding alternative
2. Note that metadata has to be either type str, int, float, or bool to be added to the document
'''

# Store the general information for an org
# collection name: org_info
class OrgInfo:
    def __init__(self, data):
        self.org_id = data['org_id']
        self.org_name = data['org_name']
        self.org_purpose = data.get('org_purpose', 'null')
        self.number_of_channels = data['number_of_channels']
        self.number_of_members = data['number_of_members']

    async def to_document(self):
        embedding = await generate_embedding(self.org_purpose)
        return Document(
            page_content=self.org_purpose,
            metadata={
                'id': self.org_id,
                'org_name': self.org_name,
                'number_of_channels': self.number_of_channels,
                'number_of_members': self.number_of_members,
            }
        ), embedding

# Store the general information for a session
# collection name: session_info_{org_id}
class SessionInfo:
    def __init__(self, data):
        self.session_id = data['session_id']
        self.org_id = data['org_id']
        self.session_name = data['session_name']
        self.session_purpose = data.get('session_purpose', '')
        self.number_of_messages = data['number_of_messages']
        self.number_of_members = data['number_of_members']
        self.last_message_timestamp = data['last_message_timestamp']
        self.first_message_timestamp = data['first_message_timestamp']

    async def to_document(self):
        embedding = await generate_embedding(self.session_purpose)
        return Document(
            page_content=self.session_purpose,
            metadata={
                'id': self.session_id,
                'org_id': self.org_id,
                'session_name': self.session_name,
                'number_of_messages': self.number_of_messages,
                'number_of_members': self.number_of_members,
                'last_message_timestamp': self.last_message_timestamp,
                'first_message_timestamp': self.first_message_timestamp,
            }
        ), embedding

# Store the general information for a member in a session
# collection name: member_info_{session_id}
class MemberInfoSession:
    def __init__(self, data):
        self.user_id = data['user_id']
        self.session_id = data['session_id']
        self.session_list_id = data['session_list_id']
        self.user_name = data['user_name']
        self.user_description = data.get('user_description', '')
        self.message_sent = data['message_sent']

    async def to_document(self):
        embedding = await generate_embedding(self.user_description)
        return Document(
            page_content=self.user_description,
            metadata={
                'id': self.user_id,
                'session_id': self.session_id,
                'session_list_id': self.session_list_id,
                'user_name': self.user_name,
                'message_sent': self.message_sent,
            }
        ), embedding


# Store the list of sessions a member is in, links to SessionInfo
# collection name: session_list_{org_id}
class SessionList:
    def __init__(self, data):
        self.user_id = data['user_id']
        self.user_name = data['user_name']
        self.org_id = data['org_id']
        self.session_ids = data['session_ids']

    async def to_document(self):
        content = str(self.user_id) + "_" + self.user_name
        embedding = await generate_embedding(content)
        return Document(
            page_content=content,
            metadata={
                'id': self.user_id,
                'user_name': self.user_name,
                'org_id': self.org_id,
                'session_ids': str(self.session_ids)
            }
        ), embedding

# Stores the chat history for each session id
# collection name: chat_history_{session_id}
class ChatHistory:
    def __init__(self, data):
        self.message_id = data['message_id']
        self.content = data['content']
        self.session_name = data['session_name']
        self.author = data['author']
        self.user_id = data['user_id']
        self.timestamp = data['timestamp']

    async def to_document(self):
        embedding = await generate_embedding(self.content)
        return Document(
            page_content=self.content,
            metadata={
                'id': self.message_id,
                'session_name': self.session_name,
                'author': self.author,
                'timestamp': self.timestamp,
            }
        ), embedding
