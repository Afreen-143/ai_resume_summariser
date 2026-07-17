from django.shortcuts import render
import PyPDF2
import docx
import re


# HOME PAGE
def home(request):

    return render(request, 'summarizer/home.html')


# UPLOAD PAGE
def upload_resume(request):

    # First open upload page
    if request.method == 'GET':

        return render(request, 'summarizer/upload.html')

    # After clicking upload button
    elif request.method == 'POST':

        uploaded_file = request.FILES['resume']

        text = ""

        # PDF FILE
        if uploaded_file.name.endswith('.pdf'):

            pdf_reader = PyPDF2.PdfReader(uploaded_file)

            for page in pdf_reader.pages:

                extracted = page.extract_text()

                if extracted:
                    text += extracted


        # DOCX FILE
        elif uploaded_file.name.endswith('.docx'):

            doc = docx.Document(uploaded_file)

            for para in doc.paragraphs:

                text += para.text + "\n"


        # TXT FILE
        elif uploaded_file.name.endswith('.txt'):

            text = uploaded_file.read().decode('utf-8')


        # EMAIL EXTRACTION
        email = extract_email(text)

        # SKILLS EXTRACTION
        skills = extract_skills(text)

        # SCORE
        score = calculate_score(skills)
        # SHORT AI SUMMARY

        summary = generate_summary(text)    

        context = {
            'email': email,
            'skills': skills,
            'score': score,
            'summary':summary
        }

        return render(request, 'summarizer/result.html', context)


# EXTRACT EMAIL
def extract_email(text):

    pattern = r'[\w\.-]+@[\w\.-]+'

    match = re.search(pattern, text)

    if match:

        return match.group(0)

    return "No Email Found"


# EXTRACT SKILLS
def extract_skills(text):

    skills_list = [

        'Python',
        'Django',
        'Java',
        'SQL',
        'HTML',
        'CSS',
        'JavaScript',
        'React',
        'Machine Learning',
        'Data Science',
    ]

    found_skills = []

    for skill in skills_list:

        if skill.lower() in text.lower():

            found_skills.append(skill)

    return found_skills


# CALCULATE SCORE
def calculate_score(skills):

    score = len(skills) * 10

    if score > 100:

        score = 100

    return score
# GENERATE SHORT SUMMARY

def generate_summary(text):

    text = text.lower()

    summary = {}

    # EDUCATION
    if 'b.tech' in text or 'btech' in text:

        summary['Education'] = 'B.Tech Graduate'

    elif 'mca' in text:

        summary['Education'] = 'Master of Computer Applications'

    else:

        summary['Education'] = 'Education details detected'


    # EXPERIENCE
    if 'intern' in text:

        summary['Experience'] = 'Internship experience available'

    elif 'developer' in text:

        summary['Experience'] = 'Software development experience'

    else:

        summary['Experience'] = 'Experience information available'


    # PROJECTS
    if 'project' in text:

        summary['Projects'] = 'Academic and technical projects'

    else:

        summary['Projects'] = 'Projects section available'


    # CERTIFICATIONS
    if 'certificate' in text or 'certification' in text:

        summary['Certifications'] = 'Certifications completed'

    else:

        summary['Certifications'] = 'Certification information available'


    # OBJECTIVE
    summary['Objective'] = 'Passionate technology enthusiast'


    return summary