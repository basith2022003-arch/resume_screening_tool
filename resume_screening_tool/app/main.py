
import os
from pyresparser import ResumeParser
from .utils import clean_text
from .model import cosine_score, jaccard_score

def parse_resume(file_path):
    try:
        data = ResumeParser(file_path).get_extracted_data()
        text = ' '.join([str(data.get('skills', '')), str(data.get('experience', '')), str(data.get('degree', ''))])
        return clean_text(text)
    except:
        return ""

def get_job_description(path='job_description.txt'):
    with open(path, 'r') as file:
        return clean_text(file.read())

def match_resumes():
    job_desc = get_job_description()
    scores = []
    
    for resume_file in os.listdir('resumes'):
        path = os.path.join('resumes', resume_file)
        resume_text = parse_resume(path)
        cos_score = cosine_score(resume_text, job_desc)
        jac_score = jaccard_score(resume_text, job_desc)
        final_score = (cos_score + jac_score) / 2
        scores.append((resume_file, final_score))
    
    sorted_scores = sorted(scores, key=lambda x: x[1], reverse=True)
    return sorted_scores
