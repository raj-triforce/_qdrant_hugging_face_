import sys
import os 

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.embeddings.generator import create_embedding

text="The supplier must provide tax documents"

vector=create_embedding(text)

print(vector)
print(len(vector))
print(type(vector))