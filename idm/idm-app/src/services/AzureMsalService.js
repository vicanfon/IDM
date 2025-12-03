// src/authConfig.js
import { PublicClientApplication } from "@azure/msal-browser";

const msalConfig = {
  auth: {
    clientId: "YOUR_VUE_APP_CLIENT_ID", // Client ID of your Vue (SPA) app registration
    authority: "https://.b2clogin.com/.onmicrosoft.com/YOUR_USER_FLOW_NAME",
    knownAuthorities: [".b2clogin.com"],
    redirectUri: "http://localhost:8080", // Must match the one in your app registration
  },
  cache: {
    cacheLocation: "sessionStorage", // or 'localStorage'
    storeAuthStateInCookie: false,
  },
};
export const msalInstance = new PublicClientApplication(msalConfig);
// Define the scopes for the token request
export const loginRequest = {
  scopes: ["openid", "profile", "offline_access", "api://YOUR_PYTHON_API_CLIENT_ID/access_as_user"],
};

/*
const msalConfig = {
  auth: {
    clientId: 'ENTER_YOUR_CLIENT_ID_HERE',
    authority: 'https://login.microsoftonline.com/ENTER_YOUR_TENANT_ID_HERE',
    redirectUri: '/', // Must be registered as a SPA redirectURI on your app registration
    postLogoutRedirectUri: '/' // Must be registered as a SPA redirectURI on your app registrationregistration
  },
  cache: {
    cacheLocation: 'localStorage' // Options are localStorage, sessionStorage, memoryStorage
  },
};
*/