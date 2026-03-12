import requests

# URL of the running microservice
BASE_URL = "http://localhost:5000"

# PDF file to upload
PDF_FILE = "sample.pdf"


def upload_pdf():
    print("Uploading PDF...")

    with open(PDF_FILE, "rb") as f:
        files = {"file": f}
        response = requests.post(f"{BASE_URL}/upload", files=files)

    if response.status_code != 200:
        print("Upload failed:", response.json())
        return None

    job_id = response.json()["job_id"]
    print("Upload successful!")
    print("Job ID:", job_id)

    return job_id


def retrieve_text(job_id):
    print("\nRequesting extracted text...")

    response = requests.get(f"{BASE_URL}/text/{job_id}")

    if response.status_code != 200:
        print("Retrieval failed:", response.json())
        return

    with open("extracted_result.txt", "wb") as f:
        f.write(response.content)

    print("Text successfully retrieved!")
    print("Saved to extracted_result.txt")


def main():
    job_id = upload_pdf()

    if job_id:
        retrieve_text(job_id)


if __name__ == "__main__":
    main()