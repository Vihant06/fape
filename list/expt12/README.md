# Experiment No. 12

## 1. API-Key Authentication

Purpose: Access a protected API using an API key.

Method: GET

URL:
https://api.nasa.gov/planetary/apod

### Steps

- Open Postman.
- Select GET.
- Enter the URL.
- Open the Authorization tab.
- Select API Key.

Enter the following details:

| Field  | Value        |
| ------ | ------------ |
| Key    | api_key      |
| Value  | DEMO_KEY     |
| Add to | Query Params |

Click Send.

Expected Status: 200 OK

### Test Without API Key

- Select No Auth.
- Remove the api_key query parameter.
- Click Send.

Expected Result: Access denied.

Expected Status: 403 Forbidden

## 2. OAuth 2.0 Authentication

Purpose: Access a protected resource using an
OAuth 2.0 access token.

Method: GET

URL: Use the protected resource URL provided
by your OAuth 2.0 API provider.

### Steps

- Open Postman.
- Select GET.
- Enter the protected resource URL.
- Open the Authorization tab.
- Select OAuth 2.0.
- Configure the following details.

| Field                 | Value                      |
| --------------------- | -------------------------- |
| Token Name            | Demo Token                 |
| Grant Type            | Client Credentials         |
| Access Token URL      | Provider's token endpoint  |
| Client ID             | Provided client ID         |
| Client Secret         | Provided client secret     |
| Scope                 | Provider's permitted scope |
| Client Authentication | As required by provider    |

- Click Get New Access Token.
- Click Use Token.
- Click Send.

Expected Status: 200 OK

The access token is sent through the HTTP header:

```text
Authorization: Bearer <access_token>
```

### Test Without Access Token

- Select No Auth.
- Remove any Authorization header.
- Click Send.

Expected Result: Access denied.

Expected Status: 401 Unauthorized

### Test Authorization Scope

- Request a token with limited permissions.
- Access a resource outside the permitted scope.
- Observe the response.

Expected Status: 403 Forbidden

## 3. API Response Analysis

Go to Scripts → Post-response.

Enter the following JavaScript code:

```javascript
console.log(pm.response.code);
console.log(pm.response.text());
console.log(pm.response.responseTime);
```

Click Send and open the Postman Console.

Observe:

- HTTP status code
- Response body
- Response time
- Authentication success or failure

## References

- https://api.nasa.gov/
- https://learning.postman.com/docs/use/send-requests/authorization/oauth-20/
