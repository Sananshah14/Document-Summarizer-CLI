import click
import os
import PyPDF2
import docx
from tasks import summary_file
from db import init_db
import time

@click.group()
def cli():
    pass

@cli.command()
@click.argument("file_path")
def summary(file_path):
    init_db()
    
    ext = os.path.splitext(file_path)[1].lower()
    text = ""

    if ext == ".txt" or ext == ".md":
        # Plain text or markdown
        with open(file_path, "r", encoding="utf-8") as f:
            text = f.read()
    
    elif ext == ".pdf":
        # PDF
        with open(file_path, "rb") as f:
            reader = PyPDF2.PdfReader(f)
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    
    elif ext == ".docx":
        # Word document
        doc = docx.Document(file_path)
        for para in doc.paragraphs:
            text += para.text + "\n"
    
    else:
        raise ValueError(f"Unsupported file type: {ext}")
        
    result = summary_file.delay(file_path, text)
    click.echo(f"Task submitted! Task ID: {result.id}")
    
    while not result.ready():
        click.echo("Processing...")
        time.sleep(2)

    click.echo("\n--- Final Summary ---\n")
    click.echo(result.get())

if __name__ == "__main__":
    cli()
