# AWS Contact Form Project

This is a **mini AWS project** demonstrating a serverless contact form workflow using AWS services.

---

## **Project Overview**

This project is a simple **Contact Form** application that:

1. Allows users to submit their contact information via a web form.
2. Sends the data to **AWS API Gateway**, which triggers a **Lambda function**.
3. The Lambda function stores the data in a **DynamoDB table**.
4. After successful submission, users are redirected to a **Success page**.
5. The contact form is hosted on **Amazon S3** as a static website.

---

## **Technologies Used**

- **AWS Lambda** – Backend logic to handle form submissions and store data in DynamoDB.  
- **Amazon API Gateway** – Exposes a REST API endpoint to receive form submissions.  
- **Amazon DynamoDB** – Stores contact form submissions.  
- **Amazon S3** – Hosts `contact.html` and `success.html` as a static website.  
- **HTML / CSS / JavaScript** – Frontend for the contact form and success page.  

---

## **Project Structure**

MiniProjectDemo/
├─ contact.html # Contact form page
├─ success.html # Success confirmation page
├─ lambda_function.py # Lambda function code
├─ README.md # This file


---

## **Setup Instructions**

### **1. S3 Hosting**

1. Create an S3 bucket and enable **Static Website Hosting**.
2. Upload `contact.html` and `success.html`.
3. Make the files public and note the website endpoint URL.
4. Open the S3 URL in a browser to see the contact form.

---

### **2. API Gateway and Lambda**

1. Create a **REST API** in API Gateway.
2. Enable **Lambda Proxy Integration**.
3. Connect the POST method to your Lambda function.
4. Deploy the API to a stage (e.g., `dev`).
5. Update `contact.html` fetch URL with your API Gateway endpoint:

```javascript
const API_URL = "https://YOUR_API_GATEWAY_URL/dev";


DynamoDB Table

Create a DynamoDB table, e.g., ContactFormTable.

Set email as the primary key.

The Lambda function will insert form submissions into this table.

How to Use

Open the S3 URL in your browser.

Fill out the contact form and click Submit.

You will be redirected to success.html after a successful submission.

Check DynamoDB to see the stored data.

Live Demo

Try the project here:
http://my-aws-contact-form.s3-website-us-east-1.amazonaws.com

Author
Mungamuru Sai Keerthana