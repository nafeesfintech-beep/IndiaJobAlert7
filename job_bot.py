import google.auth
from googleapiclient.discovery import build
from html import escape

SCOPES = ['https://www.googleapis.com/auth/blogger']
BLOG_ID = '4087394151043800860'

credentials, project = google.auth.default(scopes=SCOPES)
blogger = build('blogger', 'v3', credentials=credentials)

def create_job_draft():
    print("\n=== INDIAJOBALERT7 JOB DRAFT ===")

    title = input("Job Title: ").strip()
    organization = input("Organization: ").strip()
    category = input("Category: ").strip()
    qualification = input("Qualification: ").strip()
    last_date = input("Last Date: ").strip()
    apply_link = input("Official HTTPS Apply Link: ").strip()

    if not all([title, organization, category, qualification, last_date]):
        print("ERROR: Required details missing.")
        return

    if not apply_link.startswith("https://"):
        print("ERROR: A valid HTTPS link is required.")
        return

    content = f"""
    <h2>{escape(title)}</h2>
    <p><b>Organization:</b> {escape(organization)}</p>
    <p><b>Category:</b> {escape(category)}</p>
    <p><b>Qualification:</b> {escape(qualification)}</p>
    <p><b>Last Date:</b> {escape(last_date)}</p>
    <p><a href="{escape(apply_link, quote=True)}">Official Apply Link</a></p>
    <p>Verify all details in the official notification before applying.</p>
    <p><b>IndiaJobAlert7</b></p>
    """

    post = {
        'title': title,
        'content': content,
        'labels': [category, 'Latest Jobs']
    }

    result = blogger.posts().insert(
        blogId=BLOG_ID,
        body=post,
        isDraft=True
    ).execute()

    print("\nSUCCESS! DRAFT CREATED.")
    print("Title:", result.get('title'))
    print("Draft ID:", result.get('id'))
    print("Status:", result.get('status'))

if __name__ == "__main__":
    print("INDIAJOBALERT7 DRAFT BOT READY")
    create_job_draft()
