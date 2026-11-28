import asyncio
import io
from fastapi import UploadFile
from app.core.validator import FileValidator

# helper to run async function
def run_async(coro):
    return asyncio.run(coro)

def test_file_validate():
    print("starting test")
    
    # making a fake file object
    class FakeFile:
        def __init__(self, name, type):
            self.filename = name
            self.content_type = type
        
        async def read(self):
            return b"dummy data"
            
        async def seek(self, pos):
            pass

    try:
        f = FakeFile("test.pdf", "application/pdf")
        # I have to cast it to UploadFile so validator doesn't crash but I will just pass it
        result = run_async(FileValidator.validate(f))
        print("Success! File validated.")
    except Exception as e:
        print("Error:", e)

def test_bad_extension():
    # making a fake file object
    class FakeFile:
        def __init__(self, name, type):
            self.filename = name
            self.content_type = type
            
        async def read(self):
            return b"dummy data"
            
        async def seek(self, pos):
            pass

    try:
        f = FakeFile("test.txt", "text/plain")
        result = run_async(FileValidator.validate(f))
        print("This should not print")
    except Exception as e:
        print("Failed correctly for bad extension")

# run them
test_file_validate()
test_bad_extension()
