<template>
  <div class="hello">
    <h1>Keycloack Validtion Here!!</h1>
    <p>
      For a guide and recipes on how to configure / customize this project,<br>
      check out the
      <a href="https://cli.vuejs.org" target="_blank" rel="noopener">vue-cli documentation</a>.
    </p>
    <h3>Installed CLI Plugins</h3>
    <ul>
      <li><a href="https://github.com/vuejs/vue-cli/tree/dev/packages/%40vue/cli-plugin-babel" target="_blank" rel="noopener">babel</a></li>
      <li><a href="https://github.com/vuejs/vue-cli/tree/dev/packages/%40vue/cli-plugin-eslint" target="_blank" rel="noopener">eslint</a></li>
    </ul>
    <h3>Essential Links</h3>
    <ul>
      <li><a href="https://vuejs.org" target="_blank" rel="noopener">Core Docs</a></li>
      <li><a href="https://forum.vuejs.org" target="_blank" rel="noopener">Forum</a></li>
      <li><a href="https://chat.vuejs.org" target="_blank" rel="noopener">Community Chat</a></li>
      <li><a href="https://twitter.com/vuejs" target="_blank" rel="noopener">Twitter</a></li>
      <li><a href="https://news.vuejs.org" target="_blank" rel="noopener">News</a></li>
    </ul>
    <h3>Ecosystem</h3>
    <ul>
      <li><a href="https://router.vuejs.org" target="_blank" rel="noopener">vue-router</a></li>
      <li><a href="https://vuex.vuejs.org" target="_blank" rel="noopener">vuex</a></li>
      <li><a href="https://github.com/vuejs/vue-devtools#vue-devtools" target="_blank" rel="noopener">vue-devtools</a></li>
      <li><a href="https://vue-loader.vuejs.org" target="_blank" rel="noopener">vue-loader</a></li>
      <li><a href="https://github.com/vuejs/awesome-vue" target="_blank" rel="noopener">awesome-vue</a></li>
    </ul>
  </div>
</template>

<script>
  //import Constants from "@/utils/Constants.js";
  import { stringHasValue } from "@/utils/Utils.js";
  import { createKeycloakInstance } from "@/services/KeycloakService.js";
  export default {
    name: 'KeycloakValidationPage',
    emits: ["updateEvent"],
    components: {

    },
    props: {
      kUser: Object,
    },
    data() {
      return {
        loading: [],
        currentUser: undefined,
        dataspaceId: undefined,
        toast: {
          show: false,
          title: "",
          message: "",
          severity: ""
        }
      }
    },
    watch: {
      kUser(newValue) {
        if (newValue && newValue["authenticated"]) {
          this.fnLoad();
        }
      }
    },
    mounted() {
      if (this.kUser && this.kUser["authenticated"]) {
        this.fnLoad();
      }
    },
    methods: {
      fnLoad() {
        this.dataspaceId = undefined;
        const queryString = window.location.search;
        const urlParams = new URLSearchParams(queryString);

        if (urlParams.has('dataspaceId')) {
          this.dataspaceId = urlParams.get('dataspaceId');
          console.log(this.dataspaceId);
        }

        if (stringHasValue(this.dataspaceId)) {


          this.$axios.doGet(`${this.$apiBase}/dataspaces/get/${this.dataspaceId}`)
            .then(response => {
              //this.entity = response;
              //console.log(this.entity);
              console.log(response);
              console.log(response.validationMethod.validationData["keycloakUrl"]);
              console.log(response.validationMethod.validationData["keycloakRealm"]);
              console.log(response.validationMethod.validationData["keycloakClientId"]);
              alert("Keycloak URL: " + response.validationMethod.validationData["keycloakUrl"] + "\n" +
                "Realm: " + response.validationMethod.validationData["keycloakRealm"] + "\n" +
                "Client ID: " + response.validationMethod.validationData["keycloakClientId"]);

              const config = {
                url: response.validationMethod.validationData["keycloakUrl"],
                realm: response.validationMethod.validationData["keycloakRealm"],
                clientId: response.validationMethod.validationData["keycloakClientId"]
              };
              var keycloakObj = createKeycloakInstance(config, window.location);

              if (keycloakObj.authenticated) {
                alert("Keycloak is authenticated.  Go back to parent page.");
                //window.parent.doSomething();
                window.close();
              }
            })
            .catch(error => {
              //this.fnShowToast("Unexpected error.", "Error when loading the Dataspace information.", Constants.ToastValues.DANGER);
              console.error(error.response);
            });
        }
      },
    }
  }</script>

<!-- Add "scoped" attribute to limit CSS to this component only -->
<style scoped>
  h3 {
    margin: 40px 0 0;
  }

  ul {
    list-style-type: none;
    padding: 0;
  }

  li {
    display: inline-block;
    margin: 0 10px;
  }

  a {
    color: #42b983;
  }
</style>

