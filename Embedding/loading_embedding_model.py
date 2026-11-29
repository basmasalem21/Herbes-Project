#**********************************Importing Libraris**********************************************************
from sentence_transformers import SentenceTransformer
from config import EMBEDDING_MODEL


#*********************************Function of loading embedding model**********************************************************

def embedding_model(model_name):
  model = SentenceTransformer(model_name)
  return model


#*********************************Trying Function**********************************************************


model=embedding_model(EMBEDDING_MODEL)

