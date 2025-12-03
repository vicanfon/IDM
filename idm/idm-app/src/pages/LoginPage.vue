<template>
  <div class="form-container">
    <h2 class="form-title">Login DS2 IDM</h2>
    <div class="center">
      <dash-button keycloak-uri="http://localhost:8080" realm="demo" client-id="testapp"
                   redirectUri="http://localhost:48086/dataspaces"
                   portalUrl="http://localhost:48086/dataspaces"
                   showUnauthorizedModal="true"
                   authMethod="login-required"
                   appId="IDM"></dash-button>
                   <!--silentCheckSso="true"
                   silentCheckSsoRedirectUri="http://localhost:48086/dataspaces"-->
                   
    </div>  
  <!--<form id="frmLogin" name="frm-login" ref="frmLogin" @submit.prevent="fnSubmitForm">
      <div v-if="error" class="form-grid error">User or password incorrect.</div>
      <div class="form-grid">
        <div class="form-group">
          <label class="form-label">Username or Email</label>
          <input v-model="username" type="text" class="form-input" required>
        </div>

        <div class="form-group">
          <label class="form-label">Password:</label>
          <input v-model="password" type="password" class="form-input" required>
        </div>
      </div>
      <button type="submit" class="submit-btn">Login</button>
    </form>-->
  </div>
</template>

<script>
  import { useVuelidate } from '@vuelidate/core';
  import { required } from '@vuelidate/validators';
  import { localStorageService } from "@/services/LocalStorageService.js";

  export default {
    emits: ["updateEvent"],
    data() {
      return {
        username: undefined,
        password: undefined,
        success: false,
        error: false
      };
    },
    setup() {
      return { v$: useVuelidate() };
    },
    validations() {
      return {
        username: { required },
        password: { required }
      };
    },
    mounted() {
      var user = localStorageService.getKeycloak();
      console.log(user);
      console.log(user, user["authenticated"], user && user["authenticated"]);

      if (user && user["authenticated"]) {
        this.$emit("updateEvent", "login", true);
        //this.$router.replace({ path: '/dataspaces' })
        //this.$router.push({ name: "dataspaces" });
        window.location.replace("/dataspaces");
      }
    },
    methods: {
      //generateToken() {
      //  return Math.random().toString(36).substr(2, 9);
      //},
      fnSubmitForm() {
        
        this.error = false;

        this.v$.$validate()
          .then((result) => {
            console.log("Validate result: ", result);
            // Form is valid, proceed with submission
            //this.ds2Id = this.generateToken();
            if (result) {
              let entity = { username: this.username, password: this.password };
              this.$axios.doPost(this.$apiBase + '/authentication/login', entity)
              .then(response => {
                console.log(response);

                if (response["authenticated"])
                {
                  localStorageService.setUser(response);
                  this.$emit("updateEvent", "login", true);
                  
                  this.$refs.frmLogin.reset();
                  this.v$.$reset();
                  
                  this.$router.push({ name: "dataspaces" });
                }
                else
                {
                  this.error = true;
                  console.log("Error when logging in.");
                }
                
              })
              .catch(error => {
                alert("Error when login into application.");
                console.log(error);
              });
            }
            else
            {
              console.log(this.v$.$errors);
            }
          })
          .catch(error => {
            console.log(error);
          });
      }
    }
  }
</script>

<style scoped>
  .error {
  color: red;
  }

  .form-container {
    max-width: 800px;
    margin: 2rem auto;
    padding: 2rem;
    background: white;
    border-radius: 12px;
    box-shadow: 0 4px 6px rgba(0,0,0,0.1);
  }

  .form-title {
    color: var(--primary-color);
    margin-bottom: 2rem;
    text-align: center;
    font-size: 2rem;
  }

  .form-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 1.5rem;
    margin-bottom: 2rem;
  }

  .form-group {
    margin-bottom: 1rem;
  }

  .form-label {
    display: block;
    margin-bottom: 0.5rem;
    color: var(--accent-color);
    font-weight: 500;
  }

  .form-input {
    width: 100%;
    padding: 0.8rem;
    border: 2px solid #e0e0e0;
    border-radius: 6px;
    font-size: 1rem;
    transition: border-color 0.3s ease;
  }

    .form-input:focus {
      outline: none;
      border-color: var(--secondary-color);
      box-shadow: 0 0 0 3px rgba(66, 185, 131, 0.1);
    }

  .submit-btn {
    width: 100%;
    padding: 1rem;
    background: var(--secondary-color);
    color: white;
    border: none;
    border-radius: 6px;
    font-size: 1.1rem;
    font-weight: 600;
    cursor: pointer;
    transition: transform 0.2s ease, background 0.3s ease;
  }

    .submit-btn:hover {
      background: #3aa876;
      transform: translateY(-1px);
    }

  .success-message {
    margin-top: 2rem;
    padding: 2rem;
    background: #f0faf0;
    border-radius: 8px;
    border: 2px solid var(--success-color);
  }

  .success-title {
    color: var(--success-color);
    margin-bottom: 1.5rem;
    text-align: center;
  }


  .center {
    margin: 1rem auto 1rem auto;
    text-align: center;
    display: flex;
    justify-content: center;
  }

  @media (max-width: 768px) {
    .form-grid {
      grid-template-columns: 1fr;
    }

    .form-container {
      margin: 1rem;
      padding: 1.5rem;
    }
  }
</style>
