from sentence_transformers import SentenceTransformer
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Load the model globally (Lazy loading pattern is often better, but this is simple)
# We use 'all-MiniLM-L6-v2' which is fast and effective.
# It produces 384-dimensional vectors.
MODEL_NAME = 'all-MiniLM-L6-v2'

class EmbeddingService:
    def __init__(self):
        logger.info(f"Loading embedding model: {MODEL_NAME}...")
        try:
            self.model = SentenceTransformer(MODEL_NAME)
            logger.info("Model loaded successfully.")
        except Exception as e:
            logger.error(f"Failed to load model: {e}")
            raise e

    def get_embedding(self, text: str) -> list[float]:
        """
        Convert a string of text into a vector (list of floats).
        """
        try:
            # decode=False ensures we get a numpy array, then tolist() for JSON serialization
            vector = self.model.encode(text, convert_to_numpy=True).tolist()
            return vector
        except Exception as e:
            logger.error(f"Error generating embedding: {e}")
            return []

# Singleton instance
embedding_service = EmbeddingService()
