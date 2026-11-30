from pathlib import Path
#Current root directory 
root = Path(".")

#Folders to create 
folders= [
    "app/api",
    "app/core",
    "app/rag",
    "app/services",
    "data",
    "templates",
    "static",
    "uploads",
    "tests",
]

files = [
    "app/main.py",
    "ingest_sample_kb.py",
    "requirements.txt",
    "run.py",
    ".env",
]

#Create folders
for folder in folders:
    (root / folder).mkdir(parents=True, exist_ok=True)


#create files:
for file in files:
    (root / file).touch(exist_ok=True)
    
print("Project structure created successfully.")