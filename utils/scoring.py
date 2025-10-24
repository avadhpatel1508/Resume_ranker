import numpy as np
from sentence_transformers import util
from models.embedder import embedder

def compute_score(resume_text, job_desc):
    resume_embedding = embedder.encode(resume_text, convert_to_tensor=True)
    job_embedding = embedder.encode(job_desc, convert_to_tensor=True)
    
    similarity = util.cos_sim(resume_embedding, job_embedding)
    score = float(similarity[0][0]) * 100
    return round(score, 2)
