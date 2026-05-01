

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-065601ef38b64c7898206d4cfff1b61e-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzc2MzU2NjUsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRlMzU3LTg4MDEtNzliZi05ZjY0LTU0NTQ0NTg4Y2JkMCJdfSwicnciOnsibnMiOlsiMDE5ZGUzNTctODgwMS03OWJmLTlmNjQtNTQ1NDQ1ODhjYmQwIl19fSwicmlkIjoiM2NlYjI3YTctY2VkYy00MzY2LWIwZmItMzFhMTg4NDAzZWY0In0.QZUHKnZzFFTRsrwF6z7K0ndZBuQo-iEmhiNUhhBaqQvEAVP5CwYre5ZXBrUQ6kGqZZ-5nFBgIuJ1jv29Y8hHDg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

