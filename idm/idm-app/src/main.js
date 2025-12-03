import { createApp } from 'vue';
import App from '@/App.vue';
import router from '@/router';
import { axiosService } from "@/services/AxiosService.js";
import { localStorageService } from "@/services/LocalStorageService.js";

//import { DashButton } from 'vue-library';
import { defineCustomElements as DashButtonComponent } from 'dash-button-web/loader';
import { defineCustomElements as IceTagComponent } from 'ice-tag-component/loader';

const app = createApp(App);
app.use(router);
app.use(DashButtonComponent);
app.use(IceTagComponent);

let host = window.location.host;
let protocol = window.location.protocol;
let hostname = window.location.hostname;
let wsHost = host;
let wsPort = "ws:";
let validatorHost = host;

if (protocol == "https:") {
  wsPort = "wss:";
}

if (hostname === "localhost" || host.includes("192.168.")) {
  host = hostname + ":48087";
  wsHost = hostname + ":8000";
  validatorHost = hostname + ":8080";
}

//console.log("Host: - " + host);
//console.log("Hostname: - " + hostname);
//console.log("Protocol: - " + protocol);

app.config.globalProperties.$apiBase = `${protocol}//${host}/idm-api`;
app.config.globalProperties.$ws = `${wsPort}//${wsHost}/websocket`;
app.config.globalProperties.$axios = axiosService;
//app.config.globalProperties.$webValidator = `${protocol}//192.168.50.231:8080/validator`;
app.config.globalProperties.$webValidator = `${protocol}//${validatorHost}/validator`;

localStorageService.setUser(undefined);

app.mount('#app');
