// src/keycloak.js
import Keycloak from 'keycloak-js';

export function createKeycloakInstance(config, location) {
    /*
    var  options = {
      url: url,
      clientId: clientId,
      realm: realm
    };
    */

    const keycloak = new Keycloak(config);

    keycloak.init({
        onLoad: 'login-required',
        checkLoginIframe: false, // disable iframe session check
        pkceMethod: 'S256',
        flow: 'standard',
        enableLogging: true,
    }).then(authenticated => {
        if (!authenticated) {
          keycloak.login({ redirectUri: location });
        }
        else {
          window.close();
            // Store token in sessionStorage (not localStorage)
            //sessionStorage.setItem('kc_token', keycloak.token);
            //sessionStorage.setItem('kc_refreshToken', keycloak.refreshToken);

            //TODO: Handle successful authentication
        }
    });

    return keycloak;
}
/*
const newWindow = window.open('https://example.com', 'exampleWindow', 'width=400,height=400');

// Wait for the new window to load
newWindow.onload = function () {
    var config = {};
    // Resize the window after it finishes loading
    //newWindow.resizeTo(800, 600);
    var keycloak = createKeycloakInstance(config);
    if (keycloak.authenticated);
};

newWindow.onload = function () {
    // Resize the window after it finishes loading
    newWindow.resizeTo(800, 600);
};
"validation-keycloak"
var myWindow = window.open("", "", "width=200,height=100");*/