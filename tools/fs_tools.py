import os
from datetime import datetime
from PyPDF2 import PdfReader
from docx import Document

def read_file(filepath: str) -> dict:
    try:
        if not os.path.exists(filepath):
            return {"success": False, "error": "File not found"}

        ext = os.path.splitext(filepath)[1].lower()
        content = ""

        if ext == ".txt":
            with open(filepath, "r", encoding="utf-8") as f:
                content = f.read()

        elif ext == ".pdf":
            reader = PdfReader(filepath)
            for page in reader.pages:
                content += page.extract_text() or ""

        elif ext == ".docx":
            doc = Document(filepath)
            content = "\n".join([para.text for para in doc.paragraphs])

        else:
            return {"success": False, "error": "Unsupported file type"}

        metadata = {
            "filename": os.path.basename(filepath),
            "size": os.path.getsize(filepath),
            "modified": datetime.fromtimestamp(os.path.getmtime(filepath)).isoformat()
        }

        return {"success": True, "content": content, "metadata": metadata}

    except Exception as e:
        return {"success": False, "error": str(e)}


def list_files(directory: str, extension: str = None) -> list:
    try:
        if not os.path.exists(directory):
            return {"success": False, "error": "Directory not found"}

        files_data = []

        for file in os.listdir(directory):
            if extension and not file.lower().endswith(extension.lower()):
                continue

            path = os.path.join(directory, file)

            if os.path.isfile(path):
                files_data.append({
                    "name": file,
                    "size": os.path.getsize(path),
                    "modified": datetime.fromtimestamp(os.path.getmtime(path)).isoformat()
                })

        return {"success": True, "files": files_data}

    except Exception as e:
        return {"success": False, "error": str(e)}


def write_file(filepath: str, content: str) -> dict:
    try:
        # ALWAYS save inside outputs/
        filename = os.path.basename(filepath)   # remove any folder
        filepath = os.path.join("outputs", filename)

        os.makedirs("outputs", exist_ok=True)

        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)

        return {
            "success": True,
            "message": f"File written successfully at {filepath}"
        }

    except Exception as e:
        return {"success": False, "error": str(e)}

def search_in_file(filepath: str, keyword: str) -> dict:
    try:
        result = read_file(filepath)

        if not result["success"]:
            return result

        content = result["content"].lower()
        keyword = keyword.lower()

        matches = []
        idx = content.find(keyword)

        while idx != -1:
            start = max(0, idx - 30)
            end = idx + len(keyword) + 30

            matches.append(result["content"][start:end])
            idx = content.find(keyword, idx + 1)

        return {
            "success": True,
            "count": len(matches),
            "matches": matches
        }

    except Exception as e:
        return {"success": False, "error": str(e)}
    
def read_all_files(directory: str) -> dict:
    try:
        files_result = list_files(directory)

        if not files_result["success"]:
            return files_result

        results = []

        for file in files_result["files"]:
            path = os.path.join(directory, file["name"])
            data = read_file(path)

            if data["success"]:
                results.append({
                    "file": file["name"],
                    "content": data["content"][:500]
                })

        return {"success": True, "files": results}

    except Exception as e:
        return {"success": False, "error": str(e)}
    
def search_in_all_files(directory: str, keyword: str) -> dict:
    try:
        files_result = list_files(directory)

        if not files_result["success"]:
            return files_result

        matches = []

        for file in files_result["files"]:
            path = os.path.join(directory, file["name"])
            result = search_in_file(path, keyword)

            if result["success"] and result["count"] > 0:
                matches.append({
                    "file": file["name"],
                    "matches": result["matches"]
                })
        
        if not matches:
            return {"success": True, "message": "No matches found"}

        return {"success": True, "results": matches}

    except Exception as e:
        return {"success": False, "error": str(e)}