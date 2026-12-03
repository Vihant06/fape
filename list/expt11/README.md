# Experiment No. 11

Base URL: https://jsonplaceholder.typicode.com

No API key or authentication is required.

## 1. GET Request

Purpose: Retrieve existing data from the API.

Method: GET

URL:
https://jsonplaceholder.typicode.com/posts/1

Steps:

- Select GET in Postman.
- Enter the URL.
- Click Send.

Request Body: Not required.

Expected Status: 200 OK

## 2. POST Request

Purpose: Create a new resource.

Method: POST

URL:
https://jsonplaceholder.typicode.com/posts

Steps:

- Select POST in Postman.
- Enter the URL.
- Go to Body → raw → JSON.
- Enter the following JSON.
- Click Send.

Request Body:

```json
{
  "title": "Hello",
  "body": "Learning API",
  "userId": 1
}
```

Expected Status: 201 Created

## 3. PUT Request

Purpose: Update an existing resource.

Method: PUT

URL:
https://jsonplaceholder.typicode.com/posts/1

Steps:

- Select PUT in Postman.
- Enter the URL.
- Go to Body → raw → JSON.
- Enter the following JSON.
- Click Send.

Request Body:

```json
{
  "title": "Updated Title",
  "body": "Updated Content",
  "userId": 1
}
```

Expected Status: 200 OK

## 4. DELETE Request

Purpose: Delete an existing resource.

Method: DELETE

URL:
https://jsonplaceholder.typicode.com/posts/1

Steps:

- Select DELETE in Postman.
- Enter the URL.
- Click Send.

Request Body: Not required.

Expected Status: 200 OK

## 5. API Response Analysis

Go to Scripts → Post-response in Postman.

Enter the following JavaScript code:

```javascript
console.log(pm.response.code);
console.log(pm.response.json());
console.log(pm.response.responseTime);
```

Click Send and open the Postman Console to observe:

- HTTP status code
- JSON response body
- Response time in milliseconds

## Comparison of HTTP Methods

| Method | Purpose       | Endpoint | Status Code |
| ------ | ------------- | -------- | ----------- |
| GET    | Retrieve data | /posts/1 | 200 OK      |
| POST   | Create data   | /posts   | 201 Created |
| PUT    | Update data   | /posts/1 | 200 OK      |
| DELETE | Delete data   | /posts/1 | 200 OK      |
