import Constants from "@/utils/Constants";
import { stringHasValue } from "@/utils/Utils";

class LocalStorageService {
  constructor() {
    
  }

  setValue(key, value) {
    localStorage.setItem(key, value);
  }

  getValue(key) {
    return localStorage.getItem(key);
  }

  removeValue(key) {
    localStorage.removeItem(key);
  }

  clear() {
    localStorage.clear();
  }

  setUser(entity) {
    
    if (entity) {
      this.setValue(Constants.LocalValues.USER, JSON.stringify(entity));
    }
    else {
      console.log("Set User values to undefined.");
      this.removeValue(Constants.LocalValues.USER);
    }
  }

  setUserCompany(companyId) {
    var user = this.getValue(Constants.LocalValues.USER);
    console.log(user);
    user["organizationId"] = companyId;
    this.setValue(Constants.LocalValues.USER, JSON.stringify(user));
  }

  getUser() {
    var user = this.getValue(Constants.LocalValues.USER);
    return (stringHasValue(user)) ? JSON.parse(user) : undefined;

    //return {
    //  "username": this.getValue(Constants.LocalValues.User.USERNAME),
    //  "authenticated": this.getValue(Constants.LocalValues.User.AUTHENTICATED),
    //  "dataspaceId": this.getValue(Constants.LocalValues.User.DATASPACE_ID),
    //  "organizationId": this.getValue(Constants.LocalValues.User.ORGANIZATION_ID),
    //  "id": this.getValue(Constants.LocalValues.User.USER_ID)
    //};
  }

  removeUser() {
    this.removeValue(Constants.LocalValues.USER);
    /*
    this.removeValue(Constants.LocalValues.User.USERNAME);
    this.removeValue(Constants.LocalValues.User.AUTHENTICATED);
    this.removeValue(Constants.LocalValues.User.DATASPACE_ID);
    this.removeValue(Constants.LocalValues.User.ORGANIZATION_ID);
    this.removeValue(Constants.LocalValues.User.USER_ID);
    */
  }

}

export const localStorageService = new LocalStorageService();
