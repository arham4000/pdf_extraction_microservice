# PDF Text Extraction Microservice

## Overview

This microservice implements a program that extracts text from uploaded PDF files. The service accepts a PDF file through an HTTP API, extracts the text from the document, stores the result, and provides a **unique job ID** that can later be used to retrieve the extracted text.

This microservice demonstrates:

The system consists of two main programs:

* **app.py** – the microservice server
* **test_client.py** – a client program that demonstrates how to interact with the service

---

# Project Structure

```
pdf_microservice/
│
├── app.py                # Microservice server
├── test_client.py        # Test client demonstrating functionality
├── sample.pdf            # Example PDF used for testing
├── extracted_result.txt  # Output created by the test client
│
├── uploads/              # Stored uploaded PDFs
└── extracted/            # Extracted text files
```

The `uploads` and `extracted` directories are created automatically if they do not exist.

---

# Requirements

This service requires **Python 3** and the following libraries:

* Flask – provides the HTTP API server
* PyPDF2 – extracts text from PDF files
* requests – used by the test client to call the API

Install the dependencies using:

```
pip install Flask PyPDF2 requests
```

---

# Running the Microservice

Start the microservice server by running:

```
python app.py
```

The server will start on:

```
http://localhost:5000
```

The service will now accept PDF uploads and process extraction requests.

---

# API Endpoints

## 1. Upload PDF for Text Extraction

Endpoint:

```
POST /upload
```

Description:

Uploads a PDF file and creates a text extraction job.

Input:

* Multipart form data
* Field name: `file`
* Value: PDF file

Example response:

```
{
  "job_id": "7e1a7b61-6a8a-4f59-aec4-9b3b5b7a61cd"
}
```

The returned `job_id` uniquely identifies the extraction job.

If a non-PDF file is uploaded, the service returns an error.

---

## 2. Retrieve Extracted Text

Endpoint:

```
GET /text/<job_id>
```

Description:

Retrieves the extracted text associated with a previously uploaded PDF.

Example request:

```
GET /text/7e1a7b61-6a8a-4f59-aec4-9b3b5b7a61cd
```

Behavior:

* If the job ID exists → returns the extracted text as a `.txt` file
* If the job ID does not exist → returns a **404 error**

---

# Running the Test Client

The included test client demonstrates the complete workflow:

1. Upload a PDF
2. Receive a job ID
3. Request extracted text
4. Save the result locally

Ensure that a PDF named **sample.pdf** exists in the project folder.

Run the client:

```
python test_client.py
```

Example output:

```
Uploading PDF...
Upload successful!
Job ID: 7e1a7b61-6a8a-4f59-aec4-9b3b5b7a61cd

Requesting extracted text...
Text successfully retrieved!
Saved to extracted_result.txt
```

---

# Workflow

The system operates in the following steps:

1. The client uploads a PDF file to the microservice.
2. The server generates a **unique job ID**.
3. The PDF is saved in the `uploads` directory.
4. Text is extracted from the PDF using **PyPDF2**.
5. The extracted text is saved in the `extracted` directory as a `.txt` file.
6. The client can retrieve the text using the job ID.

---

# Example Demonstration

Terminal 1 – Start the microservice:

```
python app.py
```

Terminal 2 – Run the test client:

```
python test_client.py
```

After execution, the extracted text will be saved as:

```
extracted_result.txt
```

---
