#!/usr/bin/env python3
"""
Generate sample PDF resumes for testing the agent
"""

from fpdf import FPDF
import os

class ResumePDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 16)
        
    def add_section(self, title, content):
        self.set_font('Arial', 'B', 12)
        self.cell(0, 10, title, 0, 1)
        self.set_font('Arial', '', 11)
        self.multi_cell(0, 6, content)
        self.ln(3)

def create_resume(filename, name, skills, experience, education, years_exp):
    pdf = ResumePDF()
    pdf.add_page()
    
    # Name
    pdf.set_font('Arial', 'B', 20)
    pdf.cell(0, 10, name, 0, 1, 'C')
    pdf.set_font('Arial', '', 10)
    pdf.cell(0, 6, 'email@example.com | (555) 123-4567 | LinkedIn: linkedin.com/in/profile', 0, 1, 'C')
    pdf.ln(5)
    
    # Summary
    pdf.add_section('PROFESSIONAL SUMMARY', 
        f'Experienced software engineer with {years_exp} years of experience in developing scalable applications. '
        'Passionate about clean code, best practices, and continuous learning.')
    
    # Skills
    pdf.add_section('TECHNICAL SKILLS', skills)
    
    # Experience
    pdf.add_section('WORK EXPERIENCE', experience)
    
    # Education
    pdf.add_section('EDUCATION', education)
    
    pdf.output(filename)
    print(f"✅ Created: {filename}")

# Generate sample resumes with different quality levels

# High Quality Resume 1
create_resume(
    'sample_resumes/john_smith_senior_engineer.pdf',
    'John Smith',
    'Python, JavaScript, React, Node.js, PostgreSQL, Docker, Kubernetes, AWS, CI/CD, TDD, '
    'Microservices, REST APIs, GraphQL, Redis, MongoDB, Git, Agile/Scrum',
    '''Senior Software Engineer | Tech Corp | 2019 - Present
- Led development of microservices architecture serving 2M+ users
- Reduced API response time by 60% through optimization
- Mentored team of 5 junior developers
- Implemented CI/CD pipeline reducing deployment time by 80%

Software Engineer | StartupXYZ | 2017 - 2019
- Built RESTful APIs using Node.js and Express
- Developed React frontend applications
- Collaborated with cross-functional teams in Agile environment''',
    '''Bachelor of Science in Computer Science
University of California, Berkeley | 2017
GPA: 3.8/4.0''',
    6
)

# High Quality Resume 2
create_resume(
    'sample_resumes/sarah_johnson_fullstack.pdf',
    'Sarah Johnson',
    'Java, Spring Boot, Angular, TypeScript, MySQL, Redis, RabbitMQ, Jenkins, Docker, '
    'Kubernetes, AWS (EC2, S3, RDS), Microservices, REST APIs, OAuth, Git, JIRA',
    '''Full Stack Engineer | Enterprise Solutions Inc | 2018 - Present
- Architected and implemented microservices for financial platform
- Designed scalable database schemas handling 10M+ transactions
- Improved system reliability to 99.9% uptime
- Led migration from monolith to microservices architecture

Junior Developer | Digital Agency | 2016 - 2018
- Developed web applications using Java and Spring Framework
- Created responsive UI components with Angular
- Participated in code reviews and sprint planning''',
    '''Master of Science in Software Engineering
Stanford University | 2016
Bachelor of Science in Computer Science | 2014''',
    7
)

# Medium Quality Resume
create_resume(
    'sample_resumes/mike_chen_developer.pdf',
    'Mike Chen',
    'Python, Django, JavaScript, HTML, CSS, SQL, Git, Linux, REST APIs',
    '''Software Developer | WebDev Company | 2021 - Present
- Developed web applications using Django framework
- Wrote SQL queries and optimized database performance
- Fixed bugs and implemented new features

Intern | Local Startup | 2020
- Assisted in developing company website
- Learned Python and Django basics''',
    '''Bachelor of Science in Information Technology
State University | 2020
GPA: 3.3/4.0''',
    3
)

# Lower Quality Resume
create_resume(
    'sample_resumes/alex_brown_junior.pdf',
    'Alex Brown',
    'HTML, CSS, JavaScript, Basic Python, Git',
    '''Junior Developer | Small Agency | 2023 - Present
- Work on website updates
- Learn new technologies
- Help with testing

Freelance Web Designer | 2022 - 2023
- Created simple websites for small businesses
- Used WordPress and basic HTML/CSS''',
    '''Associate Degree in Web Development
Community College | 2022''',
    1
)

# Medium-High Quality Resume
create_resume(
    'sample_resumes/emily_davis_backend.pdf',
    'Emily Davis',
    'Go, Python, PostgreSQL, Redis, Docker, gRPC, REST APIs, Kafka, '
    'AWS, Terraform, Git, Prometheus, Grafana',
    '''Backend Engineer | Cloud Services Co | 2019 - Present
- Built high-performance APIs using Go and gRPC
- Designed distributed systems handling 1M+ requests/day
- Implemented monitoring and alerting using Prometheus
- Optimized database queries improving performance by 40%

Software Engineer | Tech Startup | 2018 - 2019
- Developed backend services using Python and Flask
- Worked with PostgreSQL and Redis for data storage
- Implemented authentication and authorization''',
    '''Bachelor of Science in Computer Engineering
Georgia Tech | 2018
Minor in Mathematics''',
    5
)

print("\n✅ All sample resumes created in ./sample_resumes/")
print("\nYou can now copy these to ./resumes/ folder to test the agent:")
print("cp sample_resumes/*.pdf resumes/")
