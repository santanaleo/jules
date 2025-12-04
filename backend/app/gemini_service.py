from fastapi import UploadFile, HTTPException
import google.generativeai as genai
import os
import shutil
import tempfile

# Configure the Gemini API
# It's better to load from environment variable
# If not present, it will fail when calling generate_content
API_KEY = os.getenv("GEMINI_API_KEY")
if API_KEY:
    genai.configure(api_key=API_KEY)

def upload_file_to_gemini(file: UploadFile):
    """
    Uploads a file to Gemini and returns the file object.
    """
    if not API_KEY:
        raise HTTPException(status_code=500, detail="Gemini API Key not configured")

    try:
        # Save uploaded file to a temporary file
        with tempfile.NamedTemporaryFile(delete=False, suffix=f"_{file.filename}") as tmp_file:
            shutil.copyfileobj(file.file, tmp_file)
            tmp_path = tmp_file.name

        # Upload the file to Gemini
        # MIME type is inferred from extension or can be passed
        # genai.upload_file supports path
        gemini_file = genai.upload_file(path=tmp_path, display_name=file.filename)

        # Clean up temp file
        os.remove(tmp_path)

        return gemini_file
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to upload file to Gemini: {str(e)}")

def chat_with_gemini(message: str, file_name: str = None):
    """
    Sends a message to Gemini, optionally with a file context.
    """
    if not API_KEY:
         # Mock response if no key for dev/testing
        return f"Gemini API Key missing. You said: {message}. File: {file_name}"

    try:
        model = genai.GenerativeModel('gemini-1.5-flash')

        content = []

        if file_name:
            # In a real app, we should store the file URI or object and retrieve it.
            # For this simple implementation, we assume the file was just uploaded
            # and we might need to list files to find it or pass the file object if we had state.
            # However, 'genai.upload_file' returns a file object that can be passed to generate_content.
            # Since we don't have persistent state here between calls in this simple function,
            # we will search for the file by display_name or assume the user just uploaded it
            # and we should ideally pass the file object handle.

            # IMPROVEMENT: The upload endpoint should return the 'name' (uri) of the file in Gemini.
            # The frontend should send this 'name' back in the chat request.
            # Let's assume 'file_name' param is actually the Gemini File Name (URI).

            try:
                # We can verify if file exists or get it
                file_obj = genai.get_file(file_name)
                content.append(file_obj)
            except Exception:
                 # If we can't find it by name, maybe it's a display name?
                 # For now, let's assume valid name is passed.
                 pass

        content.append(message)

        response = model.generate_content(content)
        return response.text
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Gemini Error: {str(e)}")
