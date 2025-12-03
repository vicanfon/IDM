import axios from "axios";

const _axiosObject = axios.create();
class AxiosService {
  constructor() {
    
  }

  doPost(path, entity) {
    return new Promise((resolve, reject) => {
      _axiosObject
        .post(`${path}`, entity)
        .then((response) => {
          if (response != undefined && response.status == 200) {
            resolve(response.data);
          } else {
            reject(this.handleError(response));
          }
        })
        .catch((error) => {
          delete error["stack"];
          reject(this.handleError(error));
        });
    });
  }

  doPut(path, entity) {
    return new Promise((resolve, reject) => {
      _axiosObject
        .put(`${path}`, entity)
        .then((response) => {
          if (response != undefined && response.status == 200) {
            resolve(response.data);
          } else {
            reject(this.handleError(response));
          }
        })
        .catch((error) => {
          delete error["stack"];
          reject(this.handleError(error));
        });
    });
  }

  doGet(path) {
    
    return new Promise((resolve, reject) => {
      _axiosObject
        .get(`${path}`)
        .then((response) => {
          if (response != undefined && response.status == 200) {
            resolve(response.data);
          } else {
            reject(this.handleError(response));
          }
        })
        .catch((error) => {
          delete error["stack"];
          reject(this.handleError(error));
        });
    });
  }

  doDelete(path) {
    return new Promise((resolve, reject) => {
      _axiosObject
        .delete(`${path}`)
        .then((response) => {
          if (response != undefined && response.status == 200) {
            resolve(response.data);
          } else {
            reject(this.handleError(response));
          }
        })
        .catch((error) => {
          delete error["stack"];
          reject(this.handleError(error));
        });
    });
  }

  handleError(error) {
    if (error.response !== undefined) {
      return {
        code: error.code,
        status: error.response.status,
        statusText: error.response.statusText,
        message: error.message,
        details: error.response.data,
      };
    }
    return error;
  }
}

export const axiosService = new AxiosService();
