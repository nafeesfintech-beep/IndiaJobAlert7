import google.auth
from googleapiclient.discovery import build

SCOPES = ['https://www.googleapis.com/auth/blogger']

credentials, project = google.auth.default(scopes=SCOPES)

blogger = build('blogger', 'v3', credentials=credentials)

blog = blogger.blogs().get(
    blogId='4087394151043800860'
).execute()

print("BLOGGER CONNECTION SUCCESSFUL!")
print("Blog Title:", blog.get('name'))
print("Blog URL:", blog.get('url'))
print("Blog ID:", blog.get('id'))
