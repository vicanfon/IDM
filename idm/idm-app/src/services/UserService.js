import { stringHasValue } from "@/utils/Utils.js";
import { axiosService } from "@/services/AxiosService.js";

class UserService {

  USER_COOKIE = "ZDZW_cookie";
  USER_KEYCLOAK = "keycloak";

  constructor() {
    
  }

  getCookie(name) {
    
    const cookies = document.cookie.split('; ');
    for (let cookie of cookies) {
      const [key, value] = cookie.split('=');
      //console.log(key, decodeURIComponent(value));
      if (key === name) {
        return decodeURIComponent(value);
      }
    }
    return null;
  }

  decodeJWT(token) {
    const base64Url = token.split('.')[1]; // La parte del payload
    const base64 = base64Url.replace(/-/g, '+').replace(/_/g, '/');
    const jsonPayload = decodeURIComponent(
      atob(base64)
        .split('')
        .map(c => '%' + ('00' + c.charCodeAt(0).toString(16)).slice(-2))
        .join('')
    );
    return JSON.parse(jsonPayload);
  }

  getCookieUser() {

    let user = undefined;

    let cookie = this.getCookie(this.USER_COOKIE);

    if (stringHasValue(cookie)) {
      try {
        user = this.decodeJWT(cookie);
      }
      catch (e) {
        console.error("Error decoding JWT: ", e);
      }
    }
    //return localStorageService.getKeycloak();
    return user;
  }

  getKeycloak() {
    var keycloakData = localStorage.getItem(this.USER_KEYCLOAK);
    return (stringHasValue(keycloakData)) ? JSON.parse(keycloakData) : undefined;
  }

  getUser(baseApi) {
    
    var kUser = this.getKeycloak();
    console.log("getKeycloak: ", kUser);

    //var kUser = this.getCookieUser();
    //console.log("getCookieUser: ", kUser);

    if (kUser != undefined) {
      console.log("User from cookie: ", kUser["preferred_username"]);
    
      /*var user = {
        username: kUser["preferred_username"],
        email: kUser["email"],
        firstName: kUser["given_name"],
        lastName: kUser["family_name"]
      };*/

      var user = {
        username: kUser["tokenParsed"]["preferred_username"],
        email: kUser["tokenParsed"]["email"],
        firstName: kUser["tokenParsed"]["given_name"],
        lastName: kUser["tokenParsed"]["family_name"]
      };

      return axiosService.doPost(`${baseApi}/authentication/get/user`, user);
    }
    throw new Error("User not authenticated.");
  }
}

export const userService = new UserService();
