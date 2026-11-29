import os
from pathlib import Path
from dotenv import load_dotenv

# Project Root
PROJECT_ROOT = Path(__file__).resolve().parent

# Load environment variables
load_dotenv(PROJECT_ROOT / ".env")


# Main Directories
DATA_INGESTION_DIR = PROJECT_ROOT / "Data_Ingestion"
RAW_DATA_DIR = PROJECT_ROOT / "Raw_Data"
CHUNKING_DIR = PROJECT_ROOT / "Chunking"
EMBEDDING_DIR = PROJECT_ROOT / "Embedding"
VECTOR_DB_DIR = PROJECT_ROOT / "Vector_Database"
IMAGES_DIR = DATA_INGESTION_DIR / "Images"


# Data Files
BOOK_PATH = RAW_DATA_DIR / "book.pdf"
OCR_EXTRACTED_DATA_PATH = RAW_DATA_DIR / "ocr_extracted_data.json"
CLEAN_DOCUMENTS_PATH = RAW_DATA_DIR / "cleaned_documents.json"
PARENT_METADATA_PATH = RAW_DATA_DIR / "parent_metadata.json"
PARENTS_CHILDREN_PATH = RAW_DATA_DIR / "parents_children.json"


# Vector Database
CHROMA_DB_PATH = VECTOR_DB_DIR / "Hierarchical_ChromaDB"


# Used Models
OCR_MODEL = "SalahALHaismawi/Nuqta-Arabic-OCR-4B"
EMBEDDING_MODEL = "BAAI/bge-m3"
LLM_MODEL = "Qwen/Qwen3-1.7B"


# Collection Names
PARENTS_COLLECTION_NAME = "Parents_Collection"
CHILDREN_COLLECTION_NAME = "Children_Collection"


# API Keys
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
QWEN_API_KEY = os.getenv("QWEN_API_KEY")
HF_TOKEN = os.getenv("HF_TOKEN")
